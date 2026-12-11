"""Keep one public installer release and retain aggregate download history."""
import datetime as dt
import json
import os
from pathlib import Path
import urllib.request

REPO = "johndimopoulos/USBShortcutGuard"
ROOT = Path(__file__).resolve().parents[1]
ASSET = "USBShortcutGuard-Setup.exe"

def api(path, method="GET", data=None):
    headers = {"User-Agent": "USBShortcutGuard-release-maintenance", "Accept": "application/vnd.github+json", "Authorization": "Bearer " + os.environ["GH_TOKEN"], "X-GitHub-Api-Version": "2022-11-28"}
    body = None if data is None else json.dumps(data).encode()
    if body is not None:
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request("https://api.github.com/repos/" + REPO + path, headers=headers, data=body, method=method)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)

def releases():
    result = []
    for page in range(1, 11):
        batch = api("/releases?per_page=100&page=" + str(page))
        result.extend(batch)
        if len(batch) < 100:
            return result
    raise RuntimeError("Release pagination limit reached; refusing partial totals")

def badge(total):
    value = str(total)
    left, right = 78, max(32, len(value) * 7 + 16)
    width = left + right
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="20" role="img" aria-label="Downloads: {value}"><title>Downloads: {value}</title><linearGradient id="g" x2="0" y2="100%"><stop offset="0" stop-color="#bbb" stop-opacity=".1"/><stop offset="1" stop-opacity=".1"/></linearGradient><clipPath id="r"><rect width="{width}" height="20" rx="3"/></clipPath><g clip-path="url(#r)"><path fill="#555" d="M0 0h{left}v20H0z"/><path fill="#0078d4" d="M{left} 0h{right}v20H{left}z"/><path fill="url(#g)" d="M0 0h{width}v20H0z"/></g><g fill="#fff" text-anchor="middle" font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="11"><text x="{left/2}" y="15" fill="#010101" fill-opacity=".3">Downloads</text><text x="{left/2}" y="14">Downloads</text><text x="{left+right/2}" y="15" fill="#010101" fill-opacity=".3">{value}</text><text x="{left+right/2}" y="14">{value}</text></g></svg>\n'''

def main():
    if os.environ.get("GITHUB_REPOSITORY") != REPO:
        raise RuntimeError("Unexpected repository; no changes made")
    latest = api("/releases/latest")
    if latest["draft"] or latest["prerelease"]:
        raise RuntimeError("No stable current release; no changes made")
    archive_count = 0
    for release in releases():
        if release["id"] != latest["id"] and not release["draft"]:
            api("/releases/" + str(release["id"]), "PATCH", {"draft": True})
            archive_count += 1
    # Authenticated release listing includes draft assets and preserves their real counters.
    all_releases = releases()
    public = [r for r in all_releases if not r["draft"]]
    if [r["id"] for r in public] != [latest["id"]]:
        raise RuntimeError("Public release state changed concurrently; retry required")
    total = sum(a["download_count"] for r in all_releases for a in r["assets"] if a["name"] == ASSET)
    output = ROOT / "downloads.json"
    old = json.loads(output.read_text(encoding="utf-8")) if output.exists() else {}
    if old.get("installer_downloads") != total or old.get("latest") != latest["tag_name"]:
        output.write_text(json.dumps({"installer_downloads": total, "latest": latest["tag_name"], "updated_at": dt.datetime.now(dt.timezone.utc).isoformat()}, indent=2) + "\n", encoding="utf-8")
    (ROOT / "downloads.svg").write_text(badge(total), encoding="utf-8")
    print(f"Public releases: 1; newly archived: {archive_count}; all-version installer downloads: {total}")

if __name__ == "__main__":
    main()

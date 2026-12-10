# USBShortcutGuard 3.1

- Detects linked launcher and disguised DLL payload chains associated with hidden-original shortcut-virus patterns.
- Verifies quarantine and checks for reappearance before reporting success.
- Fixes initial USB monitoring and improves per-file diagnostics.
- Clarifies preliminary Windows inspection limitations and incomplete results.
- Uses patched .NET compiler/runtime 8.0.34 via SDK 8.0.428.
- Validated with 43 inert regression checks; the incident's real specimen has not been retested.

[Download version 3.1 and its checksum](https://github.com/johndimopoulos/USBShortcutGuard/releases/tag/v3.1).

Choose Reinstall / update to preserve logs and quarantine. This utility does not replace antivirus or disinfect Windows itself.

---

# USBShortcutGuard 3.0

- Checks USB devices at startup and when connected.
- Quarantines files matching strong shortcut-virus signatures and restores hidden originals.
- Greek and English interface and instructions.
- Administrator-only quarantine viewer with export and permanent deletion.
- Progress window for scans lasting longer than five seconds.
- Cleanup notifications from both the tray and Start menu.
- Improved quarantine viewer layout for enlarged text and display scaling.

Download USBShortcutGuard-Setup.exe and verify SHA256SUMS.txt.

Reinstall/update preserves logs and quarantine. Complete reinstall and uninstall delete them.

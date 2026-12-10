# USBShortcutGuard 3.2

- Extended static detection of linked PrintMiner USB payload chains.
- Defender-backed quick/targeted Windows scanning and remediation during installation and engine startup.
- Rechecks service/task/file indicators and distinguishes verified remediation, unresolved results, unavailable Defender and restart requirements.
- Preserves antivirus policy and exclusions; another antivirus is not disabled.
- 59 inert regression tests and 5 mocked Defender scenarios passed. Live infected-system cleanup has not yet been validated.
- .NET 8.0.34 / Windows 10 and 11 x64 / English and Greek.

[Download version 3.2 and its checksum](https://github.com/johndimopoulos/USBShortcutGuard/releases/tag/v3.2).

Choose Reinstall / update to preserve logs and quarantine. This quick/targeted inspection does not replace antivirus or certify a clean system. Follow Windows Security and log instructions for remaining threats, restart or full/offline scanning.

---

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

# USBShortcutGuard 3.6

- Resolves the observed parent-variable VBS → BAT/CMD → DLL chain and renamed DAT/BIN payloads using bounded static inspection.
- Checks confirmed chain-derived Windows System32/SysWOW64 destinations after USB payload quarantine. Requires identical SHA-256 and verified preserved evidence; protected, signed, locked, unrelated or unverifiable targets remain pending.
- Quarantines confirmed Windows copies; verified permanent deletion is a fallback if quarantine fails. No force-unlocking, antivirus bypass or arbitrary pathname-based deletion.
- Permanently deletes verified dead same-USB root shortcuts and restores matching original visibility without changing content or read-only attributes.
- Shorter Greek/English review and incomplete-scan notifications; retains custom icons and the full blocked-script warning pop-up.
- All six components rebuilt as 3.6 on .NET 8.0.34. Validation: 238 inert regression checks plus notification runtime/layout/icon checks. Live infected-system cleanup remains to be verified.

[Download version 3.6 and SHA-256 checksum](https://github.com/johndimopoulos/USBShortcutGuard/releases/tag/v3.6).

Choose Reinstall / update to preserve logs and quarantine. Complete reinstall and uninstall delete them. The installer remains unsigned and may trigger SmartScreen reputation warnings. This targeted utility does not replace antivirus or certify a clean system.

---

# USBShortcutGuard 3.5

- Custom application icons for pause, resume and log/quarantine cleanup notifications.
- Full Greek/English warning pop-up with incomplete.ico when antivirus blocks a USB script. The message advises a full scan with the device's security software before opening files or folders.
- Includes 3.4 antivirus-assisted containment and inspection diagnostics corrections. Matching original data is preserved; blocked payloads remain pending with antivirus. No protection bypass or unsupported full-cleanup claim.
- All six components rebuilt as version 3.5 using .NET 8.0.34.
- Validation: 204 inert regression checks plus notification runtime, bilingual wrapping and six icon-asset checks. Live infected-USB cleanup remains to be verified.

[Download version 3.5 and SHA-256 checksum](https://github.com/johndimopoulos/USBShortcutGuard/releases/tag/v3.5).

Choose Reinstall / update to preserve logs and quarantine. Complete reinstall and uninstall delete them. The installer remains unsigned and may trigger SmartScreen reputation warnings. This targeted utility does not replace antivirus or certify a clean system.

---

# USBShortcutGuard 3.4 — pre-release for testing

- Current-scan antivirus rejection of a USB script can establish evidence for verified containment of directly linked shortcuts.
- Matching originals regain visibility without content changes; unrelated files/links and attributes are preserved.
- Unreadable payloads remain pending with antivirus. No bypass or unverified full-cleanup claim is made. Pre-existing orphan links without current evidence remain for review.
- Ordinary Windows service definitions are not recursively read before hash confirmation, avoiding irrelevant protected-service access failures.
- Incomplete inspection is distinguished from unresolved threat findings. I/O diagnostics include detailed causes; the old MRT.exe exception's exact cause is not yet established.
- Shorter Greek/English installer status text and accurate USB interference/review notifications.
- Validation: 204 inert regression checks. All six components rebuilt. No real malware or physical infected USB was used during development.
- Windows 10/11 x64, English/Greek, .NET 8.0.34.

[Download the 3.4 test installer and checksum](https://github.com/johndimopoulos/USBShortcutGuard/releases/tag/v3.4).

Choose Reinstall / update to preserve logs and quarantine. Complete reinstall and uninstall delete them. The installer is unsigned and may trigger SmartScreen reputation warnings. This targeted utility does not replace antivirus or certify a clean system.

---

# USBShortcutGuard 3.3

- Independent targeted Windows cleanup for supported, hash-confirmed threats, even when Defender is inactive.
- Verified non-executable quarantine copies and protected recovery evidence before directly linked service/task removal; rechecks and retry evidence for partial cleanup.
- Consistent Greek/English messages for success, failure, limited inspection and cleanup completed without confirmed protection restart.
- Logs quarantine cleanup outcomes and failed pause/resume attempts. UAC cancellation before the helper starts remains outside the helper log scope.
- Common cleanup notification mapping for tray and Start menu.
- Protects recovery evidence against concurrent quarantine deletion and installer maintenance.
- Validation: 162 inert regression checks and 5 mocked Defender scenarios. All six components compiled; Windows helpers use Native AOT where applicable.
- Windows 10/11 x64, English/Greek, .NET 8.0.34.

[Download version 3.3 and its checksum](https://github.com/johndimopoulos/USBShortcutGuard/releases/tag/v3.3).

Unknown samples and unsupported persistence are retained for review. This is not a complete antivirus or a guarantee of a clean system. Live cleanup on an infected system has not yet been validated. Follow the log and your active antivirus for remaining issues or restart requirements.

Choose Reinstall / update to preserve logs and quarantine. Complete reinstall and uninstall delete them.

---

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

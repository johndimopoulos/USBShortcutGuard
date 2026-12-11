# USBShortcutGuard 3.6

- Resolves the observed parent-variable VBS → BAT/CMD → DLL chain and renamed DAT/BIN payloads using bounded static inspection.
- Checks confirmed chain-derived Windows System32/SysWOW64 destinations after USB payload quarantine. Requires identical SHA-256 and verified preserved evidence; protected, signed, locked, unrelated or unverifiable targets remain pending.
- Quarantines confirmed Windows copies; verified permanent deletion is a fallback if quarantine fails. No force-unlocking, antivirus bypass or arbitrary pathname-based deletion.
- Permanently deletes verified dead same-USB root shortcuts and restores matching original visibility without changing content or read-only attributes.
- Shorter Greek/English review and incomplete-scan notifications; retains custom icons and the full blocked-script warning pop-up.
- All six components rebuilt as 3.6 on .NET 8.0.34. Validation: 238 inert regression checks plus notification runtime/layout/icon checks. Live infected-system cleanup remains to be verified.

[Download version 3.6 and SHA-256 checksum](https://github.com/johndimopoulos/USBShortcutGuard/releases/tag/v3.6).

Choose Reinstall / update to preserve logs and quarantine. Complete reinstall and uninstall delete them. The installer remains unsigned and may trigger SmartScreen reputation warnings. This targeted utility does not replace antivirus or certify a clean system.

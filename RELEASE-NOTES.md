# USBShortcutGuard 3.8

- Preliminary-result windows are owned by the installer, centered above it, and require acknowledgement before setup continues. The installer is temporarily disabled while a result is open; results are not permanently topmost.
- Human event messages use the installed Greek/English log language. Localized headings, outcomes, counters and error categories replace raw remediation JSON/enum dumps; paths, hashes and error codes are preserved. Existing log history is retained.
- Large candidate-file hashing is streamed with bounded memory, total-byte and time limits. Addresses the reported MRT.exe size issue without exempting it by name or assuming it is safe. Quarantine/receipt size restrictions remain unchanged; genuine inspection failures still prevent a false normal result.
- Retains USB-only monitoring at normal startup, installer-triggered preliminary inspection and current confirmed-chain-derived Windows destination checks.
- All six components rebuilt as 3.8 on .NET 8.0.34. Validation: 254 inert regression checks, 5 mocked Defender scenarios and notification runtime/layout checks. Foreground appearance on the reported PC and live infected-system cleanup remain to be verified.

[Download the current installer and SHA-256 checksum](https://github.com/johndimopoulos/USBShortcutGuard/releases/latest).

Choose Reinstall / update to preserve logs and quarantine. Complete reinstall and uninstall delete them. The installer remains unsigned and may trigger SmartScreen reputation warnings. This targeted utility does not replace antivirus or certify a clean system.

# USBShortcutGuard 3.7

- Normal Windows/protection startup starts USB monitoring only; removes the automatic background Windows/Defender preliminary scan.
- Preliminary Windows inspection remains installer-triggered during installation/reinstallation.
- During USB monitoring, a confirmed current-scan malicious chain may trigger a targeted check of only its linked Windows destinations. No general preliminary scan is launched by this path.
- Retains linked-chain detection, verified Windows copy quarantine/deletion, original-data preservation, same-USB orphan shortcut cleanup, custom icons and compact bilingual warnings.
- All six components rebuilt as 3.7 on .NET 8.0.34. Validation: 238 inert regression checks plus notification runtime/layout/icon checks. Live infected-system cleanup remains to be verified.

[Download the current installer and SHA-256 checksum](https://github.com/johndimopoulos/USBShortcutGuard/releases/latest).

Choose Reinstall / update to preserve logs and quarantine. Complete reinstall and uninstall delete them. The installer remains unsigned and may trigger SmartScreen reputation warnings. This targeted utility does not replace antivirus or certify a clean system.

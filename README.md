<p align="center">
  <img src="usbshortcutguard-logo.png" alt="USBShortcutGuard USB security logo" width="180">
</p>

<p align="center">
  <a href="https://github.com/johndimopoulos/USBShortcutGuard/releases/download/v3.3/USBShortcutGuard-Setup.exe">
    <img src="https://img.shields.io/badge/Download%20for%20Windows-0078D4?style=for-the-badge" alt="Download for Windows" height="40">
  </a>
  <br>
  <sub>Windows 10 / 11 · 64-bit · Version 3.3</sub>
</p>

<p align="center">
  <a href="https://github.com/johndimopoulos/USBShortcutGuard/releases/tag/v3.3"><img src="https://img.shields.io/github/downloads/johndimopoulos/USBShortcutGuard/v3.3/USBShortcutGuard-Setup.exe?label=3.3%20installer%20downloads&amp;color=0078D4" alt="Installer downloads"></a>
  <a href="https://github.com/johndimopoulos/USBShortcutGuard/stargazers"><img src="https://img.shields.io/github/stars/johndimopoulos/USBShortcutGuard?style=flat&amp;label=GitHub%20stars" alt="GitHub stars"></a>
</p>



# USBShortcutGuard — USB Shortcut Virus Removal for Windows

[Ελληνικά — Οδηγός στα Ελληνικά](README.el.md)

USBShortcutGuard 3.3 helps clean USB flash drives affected by shortcut viruses on **Windows 10 and Windows 11 (64-bit)**. It quarantines files matching strong shortcut-virus signatures and restores the visibility of affected original files and folders.

If your USB folders appear as shortcuts or your files have become hidden, USBShortcutGuard checks for the patterns associated with this type of infection.

## Test version 3.4 (pre-release)

[Download the 3.4 test installer](https://github.com/johndimopoulos/USBShortcutGuard/releases/download/v3.4/USBShortcutGuard-Setup.exe) · [Test release notes and checksum](https://github.com/johndimopoulos/USBShortcutGuard/releases/tag/v3.4)

This test build includes the latest USB antivirus-assisted launcher containment, original-data preservation, incomplete-inspection diagnostics and shorter installer status messages. When antivirus rejects a script during the current scan, only a directly linked, byte-verified shortcut is eligible for containment. A blocked payload remains pending; an orphan shortcut without current evidence is retained for review. The log does not report complete cleanup in these cases.

204 inert regression checks passed. Live infected-USB cleanup is still awaiting validation. Choose **Reinstall / update** to preserve logs and quarantine. Verify the checksum attached to the **3.4** release. The installer remains unsigned, so SmartScreen may show an unrecognized-app warning.

## Download USBShortcutGuard

[Download USBShortcutGuard 3.3 for Windows](https://github.com/johndimopoulos/USBShortcutGuard/releases/download/v3.3/USBShortcutGuard-Setup.exe) · [Release notes and SHA-256 checksum](https://github.com/johndimopoulos/USBShortcutGuard/releases/tag/v3.3)

1. Download **USBShortcutGuard-Setup.exe** and **SHA256SUMS.txt** from the release.
2. Compare the installer's SHA-256 hash with the checksum provided.
3. Run the installer and approve the Windows administrator prompt.
4. Allow the USB check to finish before opening suspicious shortcuts.

## What changed in 3.3

Independent targeted Windows cleanup for supported hash-confirmed threats, including when Defender is inactive. Verified quarantine, recovery evidence and directly linked persistence removal are followed by rechecks. Greek and English results now distinguish complete, failed and partial cleanup. Quarantine cleanup and failed pause/resume attempts are logged. Validated with 162 inert regression tests and 5 mocked Defender scenarios; live infected-system cleanup remains unvalidated.

## Features

- Checks USB storage connected at startup and inserted later.
- Examines suspicious shortcuts, autorun commands and related scripts without executing them.
- Quarantines confirmed shortcut-virus files and restores hidden/system attributes on affected originals.
- Performs independent targeted Windows cleanup during installation and engine startup for supported, hash-confirmed samples. Active Defender adds quick/targeted scanning and remediation; third-party antivirus is not disabled.
- Records quarantine-cleanup outcomes and failed protection pause/resume attempts, with consistent notifications from the tray and Start menu.
- Shows scan results through Windows notifications and progress for checks lasting longer than five seconds.
- Provides an administrator-only quarantine viewer with copying and permanent deletion.
- Supports **English and Greek**: Greek Windows display language selects Greek; other display languages select English.

## Installation and existing installations

Windows 10 or Windows 11, a 64-bit system and administrator approval are required. Instructions can be reopened from the application's Start menu folder.

**Reinstall/update** preserves application logs and quarantined files. **Complete reinstall** and **uninstall** delete them.

## Frequently asked questions

### Can it restore hidden USB files and folders?

It restores visibility for existing originals associated with a confirmed shortcut-virus infection. It does not recover deleted file contents.

### Is this a complete antivirus?

No. USBShortcutGuard targets USB shortcut-virus patterns and supported, hash-confirmed Windows payloads. Its independent targeted cleanup can work without Defender, but unknown variants and unsupported persistence are retained for review. Active Defender provides an additional scan. This is not a full scan or proof that Windows is free of every infection. Access failures, residual indicators, antivirus exclusions and restart requirements remain explicit in results. Review the log and scan with your active antivirus.

### Will every script be quarantined?

No. A file extension alone is not enough to trigger quarantine. Ordinary scripts should remain unchanged; detection depends on suspicious content and context.

## Support and feedback

[Report a bug](https://github.com/johndimopoulos/USBShortcutGuard/issues/new/choose) or [ask a question and suggest improvements](https://github.com/johndimopoulos/USBShortcutGuard/discussions).

For display problems, include the Windows version, screen resolution, scaling percentage and a screenshot with personal information removed. Do not upload suspected malware, quarantined files, passwords or personal data.

## Project and source code

This is the official public repository for USBShortcutGuard documentation, installer releases and feedback. Application source is maintained separately in a private repository.

John Dimopoulos — Software Engineer / IT Professor.

# USBShortcutGuard 3.9

- Installer refreshed without changing version: new event entries use local `yyyy-MM-dd HH:mm:ss` timestamps without the timezone suffix. Existing log history is retained. 258 inert regression checks passed, including both real log writers.

- Revised the 66 approved Greek/English message templates: shorter results, clear next steps and distinct success, limited, failed and restart-required outcomes.
- Preserves actual counts, paths, SHA-256 hashes, error causes and outcome-dependent warnings in event logs. Localized Defender summaries survive the log formatting pass without losing their state or counters.
- Incorporates the user-edited, shortened Greek ReadMe and matching English content.
- Retains foreground installer results, USB monitoring only at Windows startup, installer-triggered preliminary inspection and confirmed-chain-derived Windows destination checks. Detection and cleanup authorization conditions are unchanged.
- All six components rebuilt as 3.9 on .NET 8.0.34. Validation: 256 inert regression checks, 5 mocked Defender scenarios and 4 notification runtime/layout/icon checks passed. No live infected USB or actual Defender remediation was run during these checks.

[Download the current installer and SHA-256 checksum](https://github.com/johndimopoulos/USBShortcutGuard/releases/latest).

Choose Reinstall / update to preserve logs and quarantine. Complete reinstall and uninstall delete them. The installer remains unsigned and may trigger SmartScreen reputation warnings. This targeted utility does not replace antivirus or certify a clean system.

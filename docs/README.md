# Technical Documentation

This page connects the configuration, testing, and troubleshooting
procedures used in the Threat Intelligence & Phishing Detection Lab.

## Guides and evidence

| Task | Where to start |
| --- | --- |
| Understand the VM setup and network | [Lab architecture](../architecture/README.md) |
| Verify Windows Security event collection | [Windows failed-logon validation](../investigations/01-windows-failed-logon-validation.md) |
| Install and test the Wazuh rule and CDB watchlist | [Detection setup and testing](../detections/README.md) |
| Run the Python parser and review its JSON output | [Parser guide](../scripts/README.md) |
| Choose an email sample or rule test event | [Synthetic samples and test events](../sample-logs/README.md) |
| Review the manual enrichment and detection findings | [Phishing IOC investigation](../investigations/02-phishing-ioc-triage.md) |
| Find the screenshots for each milestone | [Evidence index](../screenshots/README.md) |

## Troubleshooting checks

| Symptom | Check |
| --- | --- |
| The Windows agent is offline | On the Windows VM, run `Get-Service WazuhSvc`. Check connectivity to the manager on TCP `1514` for events and TCP `1515` for enrollment. |
| A JSON test event produces no alert | Confirm the agent is watching the intended file. Use `Get-Content C:\WazuhLab\phishing-events.jsonl -Tail 1 \| ConvertFrom-Json` to check the newest record, then compare its `event_type` and `ioc_domain` with the rule. |
| PowerShell reports a file-sharing error while appending an event | Use `Out-File -Append -Encoding ascii` to append the JSON line while the agent watches the file. |
| A rule passes in `wazuh-logtest` but the live alert is missing | Confirm the manager was restarted after the rule change. Check `/var/ossec/logs/alerts/alerts.json` for the alert, then verify the time range and filters in Threat Hunting. |

## Current scope

The lab validated Windows Security event collection, custom JSON log
collection, a CDB watchlist rule, and an alert generated from Python parser
output. The investigation used manual threat intelligence enrichment.

Sysmon-based DNS collection, centralized agent configuration, and
API-based enrichment are possible extensions.
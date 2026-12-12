# Investigation 01 · Windows failed logon

## Objective

Verify that a Windows Security event generated on the lab endpoint reaches Wazuh and appears as an alert in Threat Hunting.

| Item | Value |
| --- | --- |
| Test date | December 12, 2026 |
| Windows endpoint | `SOC-WIN11-01` |
| Wazuh manager | `soc-wazuh-01` |
| Windows event | `4625` — An account failed to log on |
| Test account name | `wazuh-ingest-test` |

## Test procedure

1. On the Windows lab VM, use PowerShell to attempt a local logon with the deliberately nonexistent test account:

   ```powershell
   runas.exe "/user:$($env:COMPUTERNAME)\wazuh-ingest-test" cmd.exe
   ```

2. Enter a dummy password once when prompted. To cross-check the event at its source, open **Event Viewer → Windows Logs → Security** and look for Event ID `4625` around the time of the test.
3. In **Wazuh → Threat Hunting → Events**, set the time range to **Last 15 minutes** and run:

   ```text
   agent.name: "SOC-WIN11-01" AND data.win.system.eventID: "4625"
   ```

## Results

Wazuh returned **one matching authentication failure**. The alert matched the endpoint name and Windows event ID in the search, confirming that the Windows agent forwarded a failed-logon event and that Wazuh made it available for investigation in Threat Hunting.

This was an intentional lab-generated authentication failure. The test verifies the path from Windows event collection to a searchable Wazuh alert.

## Evidence

![Wazuh Threat Hunting result for Windows Event ID 4625](../screenshots/03-windows-4625-wazuh-alert.png)

## Reference

- [Microsoft Learn — Event 4625: An account failed to log on](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4625)

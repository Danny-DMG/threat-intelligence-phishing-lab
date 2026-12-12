# Lab Screenshots

This directory contains evidence of the Wazuh setup, Windows agent
enrollment, threat intelligence lookup, and detection tests completed
in the Threat Intelligence & Phishing Detection Lab.

## Evidence index

| Screenshot | What it shows |
| --- | --- |
| [01 · Wazuh dashboard login](01-wazuh-dashboard-login-verified.png) | The Wazuh dashboard loaded after installation and sign-in. |
| [02 · Windows agent active](02-windows-agent-active.png) | `SOC-WIN11-01` enrolled and appeared as **Active** in Wazuh. |
| [03 · Windows failed-logon alert](03-windows-4625-wazuh-alert.png) | Wazuh received a Windows Security event with Event ID `4625` from the lab endpoint. |
| [04 · VirusTotal enrichment](04-virustotal-domain-enrichment.png) | The historical phishing URL report showed 8 of 93 vendors flagging the URL. |
| [05 · Wazuh watchlist rule tests](05-wazuh-watchlist-logtest.png) | Matching and nonmatching events were tested against rule `100210` in `wazuh-logtest`. |
| [06 · Live watchlist alert](06-wazuh-phishing-watchlist-alert.png) | A synthetic JSON event forwarded by the Windows agent triggered rule `100210`. |
| [07 · Parser-generated alert](07-parser-generated-wazuh-alert.png) | The Python parser extracted the watchlisted domain from a saved email, and the resulting event triggered a Wazuh alert. |

## Related write-ups

- [Windows failed-logon validation](../investigations/01-windows-failed-logon-validation.md)
- [Phishing IOC triage and detection](../investigations/02-phishing-ioc-triage.md)
- [Python parser and Wazuh validation](../scripts/README.md)

## Screenshot guidelines

- Use descriptive filenames and keep the relevant evidence readable.
- Link each screenshot from the investigation or documentation it supports.
- Review captures for credentials, API keys, personal information, and
  organizational data before publishing.
# Threat Intelligence & Phishing Detection Lab

A SOC portfolio lab that follows a phishing indicator from email triage and
manual threat intelligence enrichment through a verified Wazuh alert. I built
a Python parser that extracts domains from saved email samples and emits JSON
events for a custom Wazuh watchlist rule.

[View the parser-generated Wazuh alert](screenshots/07-parser-generated-wazuh-alert.png)

## What I verified

- **Windows event collection:** A failed logon on the Windows 11 VM generated
  Event ID `4625` and appeared in Wazuh.
- **Phishing triage and enrichment:** I compared the sender, reply-to, and link
  domains in a synthetic email, then used VirusTotal and Microsoft Threat
  Intelligence to assess a separately documented phishing indicator.
- **Watchlist detection:** Wazuh rule `100210` fired for the listed domain and
  stayed quiet for the nonmatching test event in `wazuh-logtest`.
- **End-to-end validation:** The Python parser extracted the watchlisted domain
  from a defanged link in a synthetic email. The Windows agent forwarded the
  resulting event, and the alert appeared in Wazuh Threat Hunting.

## Start here

| Resource | What it covers |
| --- | --- |
| [Phishing IOC investigation](investigations/02-phishing-ioc-triage.md) | Domain comparison, manual enrichment, and Wazuh validation |
| [Windows failed-logon investigation](investigations/01-windows-failed-logon-validation.md) | Baseline check that Windows security events reach Wazuh |
| [Detection setup and tests](detections/README.md) | Install the rule and watchlist, then test a match and a nonmatch |
| [Python parser](scripts/extract_email_iocs.py) and [sample logs](sample-logs/) | Reproduce the domain extraction and test the rule with sample events |
| [Lab architecture](architecture/README.md) | Wazuh manager, Windows endpoint, and lab network |

## Preview the parser output

From the repo root on Windows with Python 3.13 installed, run:

```powershell
py -3.13 .\scripts\extract_email_iocs.py .\sample-logs\synthetic-watchlist-match.eml
```

The parser prints one JSON record per domain. In the matching sample,
`vidmemax.com` appears with `body_url` as its source.

## Lab environment

- **Wazuh 4.14.11** on Ubuntu Server 24.04 LTS
- **Windows 11** endpoint with the Wazuh agent and Python 3.13.17
- **VirtualBox** with a host-only network for communication between the lab VMs
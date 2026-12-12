# Lab Architecture

## Overview

The Threat Intelligence & Phishing Detection Lab is a SOC portfolio project
covering phishing triage, threat intelligence enrichment, detection engineering,
and incident investigation. It builds on my Wazuh SOC Home Lab. For this project,
I rebuilt the Wazuh server and enrolled a Windows 11 endpoint in VirtualBox.

## Lab Components

| Component | Purpose |
| --- | --- |
| Windows 11 host | Runs VirtualBox and provides browser access to the Wazuh dashboard |
| Oracle VirtualBox | Runs the Ubuntu and Windows lab VMs |
| Ubuntu Server 24.04 LTS VM (`SOC-WAZUH-01`) | Runs the Wazuh 4.14.11 manager, indexer, and dashboard |
| Windows 11 VM (`SOC-WIN11-01`) | Generates Windows Security events and runs the Python email parser |
| Wazuh agent | Forwards Windows Security events and the lab's JSON log to the manager |
| Python 3.13 | Extracts domains from saved email samples and prints JSON observations |
| VirusTotal and Microsoft Threat Intelligence | Provide vendor classifications and historical campaign context for manual enrichment |
| GitHub | Stores the documentation, detection rule, watchlist, test samples, and investigation evidence |

## Lab Network

Both VMs use NAT for internet access and share a VirtualBox host-only network
for lab traffic. The host-only subnet is `192.168.56.0/24`.
`SOC-WAZUH-01` uses the static address `192.168.56.10`, and `SOC-WIN11-01`
receives its host-only address through DHCP.

```mermaid
flowchart TB
    endpoint["SOC-WIN11-01"]
    agent["Windows Wazuh agent"]
    manager["SOC-WAZUH-01 at 192.168.56.10"]
    host["Windows host browser"]

    endpoint -->|"Windows Security and JSON logs"| agent
    agent -->|"TCP 1514 for events and TCP 1515 for enrollment"| manager
    host -->|"HTTPS 443 for dashboard access"| manager
```

## Validated Workflow

1. Verified Windows Security event collection with a failed-logon event (`4625`).
2. Compared sender, reply-to, and link domains in a synthetic email, then manually
   enriched a separate, publicly documented phishing indicator.
3. Added the documented domain to a Wazuh CDB watchlist. Tested custom rule
   `100210` with matching and nonmatching JSON events.
4. Ran the Python parser on a synthetic email and appended its JSON output to
   the monitored log on `SOC-WIN11-01`.
5. Confirmed that the Windows agent forwarded the event and that the matching
   domain generated an alert in Wazuh Threat Hunting.

## Design Principles

- Reuse existing lab infrastructure where practical.
- Prioritize free and open-source tools.
- Use synthetic data and safe testing methods.
- Protect API keys and sensitive information.
- Validate detections before deploying them.
- Document technical decisions and investigation findings.

## Implementation Status

**Implemented and validated in the lab.** The Windows agent forwarded both
native Windows Security events and synthetic JSON observations. I verified
the watchlist rule with a positive and negative test in `wazuh-logtest` and
confirmed a parser-generated alert in Threat Hunting.

- [Windows event collection validation](../investigations/01-windows-failed-logon-validation.md)
- [Phishing IOC investigation](../investigations/02-phishing-ioc-triage.md)
- [Parser-generated Wazuh alert](../screenshots/07-parser-generated-wazuh-alert.png)
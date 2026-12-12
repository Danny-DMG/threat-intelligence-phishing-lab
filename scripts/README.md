# Threat Intelligence Scripts

## Overview

[`extract_email_iocs.py`](extract_email_iocs.py) extracts domain indicators from
saved `.eml` files. It reads the `From` and `Reply-To` headers and links in the
plain-text body. It then prints one JSON record per unique domain, with a
`source_fields` value showing where the domain appeared.

The parser uses the Python standard library and was tested on Python 3.13.17
on `SOC-WIN11-01`.

## Preview the output

From the repo root, run this in PowerShell:

```powershell
py -3.13 .\scripts\extract_email_iocs.py .\sample-logs\synthetic-phishing.eml
```

The sample should produce three JSON records:

| Source | Expected domain |
| --- | --- |
| `From` | `contoso.example` |
| `Reply-To` | `account-review.example` |
| Body link | `signin.account-review.example` |

To preview the watchlist match, run the same command with
`.\sample-logs\synthetic-watchlist-match.eml`. That sample produces a record
for `vidmemax.com` with `body_url` in `source_fields`.

## Wazuh validation

I appended the parser output to `C:\WazuhLab\phishing-events.jsonl` on the
Windows lab VM. The Wazuh agent collected it, and the watchlisted domain
triggered rule `100210` in Threat Hunting.

- [Parser-generated alert](../screenshots/07-parser-generated-wazuh-alert.png)
- [Watchlist rule setup and tests](../detections/README.md)
- [Phishing IOC investigation](../investigations/02-phishing-ioc-triage.md)

## Threat intelligence enrichment

I reviewed an existing VirusTotal URL report and Microsoft Threat
Intelligence reporting during manual triage. API-based enrichment is a
potential extension. Sources to evaluate include VirusTotal, AlienVault
Open Threat Exchange (OTX), and URLhaus.

## Security considerations

- Use synthetic email samples when testing the parser and detection.
- Store API credentials in environment variables or excluded local config files.
- Submit only indicators approved for sharing with public intelligence services.
- Follow each provider's usage limits.
- Record the source and date of reputation findings so analysts can use them
  alongside other evidence.

## Implementation status

**Implemented and validated:** Domain extraction, JSON event output, and a
parser-generated Wazuh alert.
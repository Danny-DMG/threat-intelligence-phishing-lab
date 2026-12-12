# Investigation 02 · Phishing IOC triage

## Objective

Compare the domains in a synthetic email, manually enrich a publicly documented phishing indicator, and verify that a Wazuh watchlist rule alerts when the Windows lab endpoint logs that indicator.

## Synthetic email sample

| Field | Sample value | Domain noted |
| --- | --- | --- |
| `From` | `notifications@contoso.example` | `contoso.example` |
| `Reply-To` | `helpdesk@account-review.example` | `account-review.example` |
| Link in message | `hxxps://signin[.]account-review[.]example/session` | `account-review.example` |

## Initial findings

- The `Reply-To` address and the link share `account-review.example`. The full hostname in the link is `signin.account-review.example`, a subdomain of `account-review.example`.
- The `From` address uses `contoso.example`. A reply would go to the `Reply-To` address at `account-review.example`, and the link also points to a host under that domain.
- I would prioritize `account-review.example` and its `signin` subdomain for manual enrichment in an equivalent real case. The domain match connects two elements of the message. Reputation and ownership would require separate evidence.

## Manual enrichment

I used `vidmemax[.]com` as a separate example for the reputation lookup. Microsoft Threat Intelligence documented the domain as part of Star Blizzard's 2024 spear-phishing infrastructure.

| Evidence | Observation |
| --- | --- |
| Lookup date | December 12, 2026 |
| Artifact analyzed | `hxxp://vidmemax[.]com/` (VirusTotal URL report) |
| VirusTotal analysis timestamp | December 7, 2026 at 13:04:34 UTC |
| Vendor flags | 8 of 93 |
| Example verdicts | Fortinet, Kaspersky, and Sophos labeled it **Phishing**. Bitdefender labeled it **Malware**. |

Several vendors independently classified the URL as phishing, which is consistent with Microsoft's historical reporting. I used that evidence to select the domain for the lab watchlist. The vendor count describes that analysis snapshot. Current activity remains unverified.

- [VirusTotal URL report screenshot](../screenshots/04-virustotal-domain-enrichment.png)
- [Microsoft Threat Intelligence report](https://www.microsoft.com/en-us/security/blog/2023/12/07/star-blizzard-increases-sophistication-and-evasion-in-ongoing-attacks/)

## Wazuh detection

The Wazuh manager, `soc-wazuh-01`, ran Wazuh **4.14.11**. I registered a CDB list named `phishing-domains` with `vidmemax.com` as an exact-match key. Custom rule `100210` (level 7) checks `ioc_domain` for events whose `event_type` is `phishing_ioc_observation`.

On `SOC-WIN11-01`, I configured the Wazuh agent to collect `C:\WazuhLab\phishing-events.jsonl` as single-line JSON. The domain was represented as text in the synthetic log event.

I used these two events in `wazuh-logtest`, then appended the matching event to the monitored Windows log file for the end-to-end test:

```jsonl
{"event_type":"phishing_ioc_observation","ioc_domain":"vidmemax.com"}
{"event_type":"phishing_ioc_observation","ioc_domain":"contoso.example"}
```

## Validation results

| Test | Observed result |
| --- | --- |
| Matching domain in `wazuh-logtest` | The JSON decoder extracted `vidmemax.com`, and rule `100210` fired at level 7. |
| Nonmatching domain in `wazuh-logtest` | The test event with `contoso.example` did not trigger rule `100210`. |
| Matching event sent from `SOC-WIN11-01` | The Windows agent forwarded the synthetic event. Wazuh displayed **Phishing lab: domain matched the IOC watchlist** in Threat Hunting. |

I used this query in **Threat Hunting → Events** to find the live alert:

```text
agent.name: "SOC-WIN11-01" AND rule.id: "100210"
```

- [Matching and nonmatching rule tests](../screenshots/05-wazuh-watchlist-logtest.png)
- [Live Wazuh alert from the Windows agent](../screenshots/06-wazuh-phishing-watchlist-alert.png)

The end-to-end test verified that Wazuh collected a Windows log entry, extracted the domain, matched it against the watchlist, and generated a searchable alert.

## Manual enrichment · Published phishing indicator

I reviewed the existing VirusTotal report for `hxxp://vidmemax[.]com/` as a
separate example from the synthetic email. Microsoft documented the domain
as part of Star Blizzard's 2024 spear-phishing infrastructure.

| Evidence | Result |
| --- | --- |
| Lookup date | December 12, 2026 |
| VirusTotal URL analysis | December 7, 2026 at 13:04:34 UTC |
| Vendor flags | 8 of 93 |
| Example verdicts | Fortinet and Sophos reported Phishing. BitDefender reported Malware. SOCRadar reported Malicious. |

**Assessment:** Multiple vendors classified the URL as phishing, consistent
with Microsoft's historical reporting. I would prioritize a match for
analyst review and record the analysis date alongside the verdicts.
Current activity remains unverified.

[Source: Microsoft Threat Intelligence](https://www.microsoft.com/en-us/security/blog/2023/12/07/star-blizzard-increases-sophistication-and-evasion-in-ongoing-attacks/)

[View the VirusTotal evidence](../screenshots/04-virustotal-domain-enrichment.png)
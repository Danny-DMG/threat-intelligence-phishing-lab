# SOC Investigations

This directory documents the investigations completed in the Threat
Intelligence & Phishing Detection Lab. Each write-up describes the test,
the evidence collected, and the conclusions supported by that evidence.

## Completed investigations

| Investigation | What I verified |
| --- | --- |
| [01 · Windows failed-logon validation](01-windows-failed-logon-validation.md) | Windows Event ID `4625` from `SOC-WIN11-01` appeared in Wazuh Threat Hunting. This established that the agent was forwarding Windows Security events. |
| [02 · Phishing IOC triage](02-phishing-ioc-triage.md) | I compared domains in a synthetic email, reviewed a published phishing indicator in VirusTotal, and validated Wazuh watchlist rule `100210` with matching and nonmatching test events. |

The phishing investigation also includes a live alert from a synthetic JSON
event forwarded by the Windows agent. A follow-up test verified the same
rule with output from the [Python email parser](../scripts/README.md).
[View the parser-generated alert](../screenshots/07-parser-generated-wazuh-alert.png).

## Investigation workflow

1. Identify an alert or an indicator worth investigating.
2. Record the relevant endpoint, timestamp, event fields, and rule ID.
3. Look up public indicators when enrichment is relevant.
4. Compare the source evidence, enrichment findings, and detection results.
5. Assess the activity based on the available evidence.
6. Document the outcome and any follow-up actions.

## Investigation report structure

- Title, date, and objective
- Event summary and relevant indicators
- Threat intelligence findings, when applicable
- Supporting evidence and analysis
- Final assessment and disposition
- Detection improvements or lessons learned

## Investigation principles

- Use controlled, authorized lab activity.
- Separate confirmed evidence from assumptions.
- Treat reputation results as supporting evidence and record their dates.
- Document detection scope, limitations, and test outcomes.
- Keep credentials, private user data, and organizational information out of
  published evidence.
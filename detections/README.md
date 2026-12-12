# Wazuh Detection Engineering

## Overview

This directory contains custom Wazuh detection rules, decoders, and supporting documentation developed for the Threat Intelligence & Phishing Detection Lab.

The goal is to identify suspicious activity involving domains, URLs, and phishing-related indicators.

## Detection Objectives

- Identify DNS queries associated with known malicious indicators.
- Detect suspicious URL activity in supported security logs.
- Correlate relevant security events with threat intelligence findings.
- Distinguish potentially malicious activity from benign events.
- Reduce false positives through testing and rule refinement.

## Detection Development Workflow

1. Define the suspicious behavior or indicator to detect.
2. Identify the required log source and event fields.
3. Develop the appropriate Wazuh decoder or detection rule.
4. Test the detection using synthetic events.
5. Validate expected alerts and non-alerting behavior.
6. Document results, limitations, and improvements.

## Testing Approach

Custom detection rules will initially be tested using Wazuh's `wazuh-logtest` utility.

Testing will include:

- **Positive tests:** Events expected to trigger a detection.
- **Negative tests:** Benign events that should not trigger the detection.
- **Edge cases:** Events used to identify unexpected matching behavior.

After successful testing, rules may be deployed to the lab's Wazuh manager for further validation.

## Implementation Status

**Status:** In Progress.

## Reproduce the phishing watchlist detection

This lab uses Wazuh 4.14.11. Rule `100210` checks the `ioc_domain` field
in a JSON email observation against the phishing domain watchlist.

1. From the repo root on the Wazuh manager, copy the
   [watchlist](phishing-domains) and [rule](phishing_watchlist_rules.xml):

   ```bash
   sudo cp detections/phishing-domains /var/ossec/etc/lists/
   sudo cp detections/phishing_watchlist_rules.xml /var/ossec/etc/rules/
   ```

2. In `/var/ossec/etc/ossec.conf`, add this line inside the existing
   `<ruleset>` block:

   ```xml
   <list>etc/lists/phishing-domains</list>
   ```

3. Validate the configuration, restart the manager, and open the rule tester:

   ```bash
   sudo /var/ossec/bin/wazuh-analysisd -t &&
     sudo systemctl restart wazuh-manager &&
     sudo /var/ossec/bin/wazuh-logtest
   ```

4. Paste each line from the [sample events](../sample-logs/phishing-watchlist-tests.jsonl)
   into `wazuh-logtest` one at a time. The `vidmemax.com` event should
   trigger rule `100210` at level 7. The `contoso.example` event should
   decode as JSON without triggering that rule.

See the [investigation write-up](../investigations/02-phishing-ioc-triage.md)
for the test results and the live alert from the Windows agent.
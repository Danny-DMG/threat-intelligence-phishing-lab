# Synthetic Email Samples and Test Events

## Overview

This directory contains the saved email samples and JSON events used to
validate the phishing domain watchlist. The samples let readers repeat the
manual domain comparison, preview the Python parser's output, and test
Wazuh rule `100210`.

## Sample files

| File | Use it to | Expected result |
| --- | --- | --- |
| [`synthetic-phishing.eml`](synthetic-phishing.eml) | Repeat the initial email triage and preview the parser | Three domains are extracted. The reply address and body link share `account-review.example`. |
| [`synthetic-watchlist-match.eml`](synthetic-watchlist-match.eml) | Generate a matching event with the Python parser | The parser emits `vidmemax.com` with `body_url` in `source_fields`. |
| [`phishing-watchlist-tests.jsonl`](phishing-watchlist-tests.jsonl) | Test the matching and nonmatching cases in `wazuh-logtest` | Only the `vidmemax.com` event triggers rule `100210`. |

The watchlist sample contains a defanged link to a publicly documented
historical phishing indicator. The email and log events are synthetic lab data.

## Repeat the tests

1. Run the [Python parser](../scripts/README.md) against each `.eml` file and
   review the JSON output.
2. Paste each line of `phishing-watchlist-tests.jsonl` separately into
   `wazuh-logtest`. Follow the [detection setup guide](../detections/README.md)
   to load the rule and watchlist first.
3. Confirm that `vidmemax.com` triggers rule `100210` at level 7 and that
   `contoso.example` serves as the nonmatching control.

## Validation status

**Implemented and tested.** Both rule test cases behaved as expected in
`wazuh-logtest`. I also sent the matching parser output through the Windows
agent's monitored JSON file and confirmed the alert in Threat Hunting.

- [Rule test evidence](../screenshots/05-wazuh-watchlist-logtest.png)
- [Parser-generated Wazuh alert](../screenshots/07-parser-generated-wazuh-alert.png)
- [Investigation write-up](../investigations/02-phishing-ioc-triage.md)
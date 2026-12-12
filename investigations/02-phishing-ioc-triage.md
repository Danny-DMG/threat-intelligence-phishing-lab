# Investigation 02 · Phishing IOC triage

## Objective

Review the sender, reply address, and link in a synthetic email to identify the domains involved and determine which one to prioritize for manual enrichment.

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

## Status

Initial domain comparison complete. This case uses synthetic data. Manual enrichment of a publicly documented indicator is the next exercise.

# Security

## Reporting a problem

Please report a suspected vulnerability privately to the maintainer, Walter Guevara, through the contact details on the GitHub profile of the repository owner. Do not open a public issue for it. Include what you did, what you expected, and the commit you tested. You will get an acknowledgement; there is no service-level promise, because this is a hackathon demonstration maintained by one person.

## Scope

Nudge is a local simulation: sample products, a mock payment step and a simulated phone. It is not production ready and has had no independent security review. The README sections "Security model as enforced" and "Limitations" list what is and is not protected. Reports about the loopback server, the MCP endpoint, token handling, the approval path and the receipt ledger are the most useful.

## Secrets in this repository

There are no real secrets. Specifically:

- The receipts are signed with the core's public demo key unless you set `APPROVAL_RECEIPT_HMAC_KEY`. Demo mode is stamped on every receipt, and receipts signed this way prove nothing to a third party.
- The two bearer tokens (page and host) are generated fresh on every run and are not stored in the repository. Anyone who can load the page from the same machine can read the page token; that is a stated limit of the demo.
- The card last four ("4242") and all products, prices and delivery dates are sample data.
- Please do not put real card numbers, real credentials or personal data into the demo.

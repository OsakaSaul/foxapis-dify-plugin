# FoxAPIs plugin for Dify

Company and people data inside a Dify workflow or agent: work emails, SEC Form D raises, US layoff records, executive changes, vendor risk and public-company ownership. Every record that has a public source carries a link to it.

Source: https://github.com/OsakaSaul/foxapis-dify-plugin
Contact: hello@foxapis.com (privacy: https://foxapis.com/privacy, terms: https://foxapis.com/terms)

## Tools

| Tool | What it does | Key needed |
| --- | --- | --- |
| `find_form_d_filings` | Find SEC Form D filings by company name | no |
| `find_warn_notices` | Find US state WARN layoff notices by employer name | no |
| `list_form_d_raises` | List Form D raises, filter by state, industry, amount, dates | yes |
| `list_layoffs` | List US layoff records (WARN notices and 8-K Item 2.05) | yes |
| `get_executive_changes` | Appointments and departures from 8-K Item 5.02 | yes |
| `get_ownership` | Who holds a US public company, from its SEC filings | yes |
| `check_vendor_risk` | Dated, sourced warning signs about the company behind a service | yes |
| `find_email` | Best work email for a person at a company domain, with its check result | yes |
| `enrich_person` | Resolve a person to contact details from a name and company or profile link | yes |

Paid tools are charged per call in credits; the current prices are on https://foxapis.com/pricing. A call that returns nothing is not charged.

## Setup

1. Create a FoxAPIs key (no card, free starting credits): https://foxapis.com/trial
2. In Dify, install the plugin, open its authorization and paste the key into **FoxAPIs key**.
3. Add a FoxAPIs tool to a workflow node or to an agent.

The two free tools work without a key. The key is sent only to https://api.foxapis.com as a bearer token; the free tools call https://foxapis.com/mcp.

## Connection requirements

Outbound HTTPS to `api.foxapis.com` and `foxapis.com`. No inbound endpoints, no files, no other network destinations. Python 3.12, `dify_plugin>=0.4.0,<0.7.0`.

## Notes

- `find_email` and `enrich_person` take a person's name and company. Do not use any output of this plugin for credit, employment or housing eligibility decisions (see the terms).
- A Form D is a notice of a raise, not a funding announcement. Layoff records are notices, not company counts, and only the states we cover are included.

## Privacy

See `PRIVACY.md`. The plugin stores nothing and has no analytics.

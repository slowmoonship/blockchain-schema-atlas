# BigQuery and Dune research access

Official terms, quotas, plans, prices and permissions on this page were checked on **2026-12-01**. The comparison concerns individual on-chain research and uses documentation as evidence for the current access conditions.

| Research activity | BigQuery Sandbox | Dune Free after trial |
| --- | --- | --- |
| Browse | View public datasets in BigQuery Studio | Browse public dashboards and queries and view saved work |
| Execute your own SQL | Up to 1 TiB of processed query data per month, within Sandbox quotas | Requires an active trial with remaining credits or a paid plan |
| Programmatic access | Authenticated BigQuery access with applicable dataset permissions and quotas | Dune Data API requires an active trial or a paid plan and API authentication |

Sources for the table are the [Google Cloud Sandbox docs](https://docs.cloud.google.com/bigquery/docs/sandbox), [Dune credits docs](https://docs.dune.com/resources/credits-billing/how-credits-work), and [Dune API billing docs](https://docs.dune.com/api-reference/overview/billing).

## BigQuery

Sandbox offers a path to running SQL against accessible public datasets without setting up a Cloud Billing account or providing a credit card. Google documents a 10 GiB lifetime storage quota and 60-day expiry for tables, views, and partitions. Sandbox excludes features such as streaming and DML. The Atlas BigQuery study used metadata API access and executed four bounded SQL sample jobs totaling 40 MiB processed. The study recorded processed bytes and collected no dollar cost. [Sandbox quotas](https://docs.cloud.google.com/bigquery/docs/sandbox) · [BigQuery billing units](https://cloud.google.com/bigquery/pricing) · [Atlas V0.1 review](review_v0.1.md)

## Dune

Dune documents a new-account trial with Plus features and 2,500 total credits for up to seven days. The trial expires when time or credits run out, whichever comes first. Adding a card places a hold for the plan amount. Cancelling releases the hold, while keeping the plan results in a charge when the trial ends. On the Free plan, public dashboards and queries remain browsable, with 0 monthly credits and no SQL execution or API entitlement. [Dune pricing](https://dune.com/pricing) · [Dune credits docs](https://docs.dune.com/resources/credits-billing/how-credits-work)

As checked on 2026-12-01, Analyst lists 4,000 credits per month at $75/month or $780/year. Plus lists 25,000 credits per month at $399/month or $4,188/year. Enterprise terms are custom. API capabilities depend on the plan and endpoint. Dune documents 10 credits per MB of query results exported for Analyst and 2 credits per MB for Plus, in addition to execution charges based on compute. The Queries endpoint group is listed for Plus and Enterprise. The study did not purchase a subscription or execute DuneSQL. [Dune credits docs](https://docs.dune.com/resources/credits-billing/how-credits-work) · [Dune API billing docs](https://docs.dune.com/api-reference/overview/billing)

Spellbook provides a separate source-reading route. Spellbook 3.0.0 is source-available under BSL 1.1, with Dune Analytics AS as licensor and a stated Change Date of 2027-03-03. The license includes use restrictions. The [publication review](dune_publication_review.md) records the attribution and scope. [Spellbook license](https://github.com/duneanalytics/spellbook/blob/7b03f9a6c903374db96e758ede97b3ab6524cfc5/LICENSE)

For an individual researcher, BigQuery Sandbox can support independent queries within the byte quota, while Dune's Free plan supports inspecting existing public analyses and its documentation. Comparing the cost of one query across services would require a common workload and measured usage on both. BigQuery's on-demand bytes processed and Dune's resource-based credits have no shared billing unit or published per-query conversion.

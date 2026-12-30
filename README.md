# ServiceOps AI | Customer Support Analytics

An end-to-end business intelligence portfolio case study by Faris Aloufi, exploring customer-support performance through Python, SQLite, Excel and Power BI.

> All 5,000 tickets are synthetic. This is a descriptive analytics demonstration, not evidence of real company performance or a deployed AI product.

## Business questions
- How consistently does support meet first-response targets?
- Which priorities, categories and departments warrant investigation?
- Where can a team monitor its open-ticket workload and resolution experience?

## Executive findings

| Metric | Result |
|---|---:|
| Tickets | 5,000 |
| Resolved / open | 4,605 / 395 |
| First-response SLA | 84.26% |
| Mean first response | 1.65 h |
| Mean resolution (resolved) | 8.47 h |
| Mean CSAT (resolved) | 4.19 / 5 |
| High-priority first-response SLA | 38.33% (371/968) |

**Recommended investigation:** Review high-priority queue handling and escalation. High priority accounts for 597 of 787 missed first-response targets (75.9%). Track SLA by priority and category weekly, then test interventions on real operational data. The targets differ by priority and simulation does not establish causes.

Delivery (1,916 tickets) and returns/refunds (1,311) represent 64.54% of ticket volume.

Source: [reproducible SQL output](analysis_summary.txt), [data dictionary](data/data_dictionary.txt), and [SQL views](sql/analysis.sql). No dashboard filters applied to the figures above.

## Power BI dashboard

Download the [Power BI Desktop report](powerbi/ServiceOps_AI.pbix) and [Excel snapshot](data/support_tickets.xlsx). The report contains an imported snapshot. To refresh, update its workbook source path in Power BI and keep the support_tickets worksheet and field names unchanged. The PBIX requires Power BI Desktop.

## Reproduce the analysis

With Python 3 (standard library only), from the project root:

```bash
python python/run_analysis.py
python python/validate_data.py
```

To regenerate the CSV deliberately, run `python python/data_processing.py`. This overwrites the CSV; the Excel and PBIX snapshots are not refreshed automatically. Re-run validation and update both snapshots if the data changes.

## Repository map

- [data/](data/) — CSV, Excel snapshot, field definitions
- [python/](python/) — seeded data generator, SQL runner, validation
- [sql/](sql/) — SQLite staging schema, cleaned and analytical views
- [powerbi/](powerbi/) — Power BI report
- [documentation/](documentation/) — Arabic findings report

## Methodology and limitations

One row per synthetic ticket opened from January 1 to December 20, 2025. Calendar-month volume counts opening dates; December is partial. First-response targets: High 1h, Medium 4h, Low 8h; SLA is the share at or below each ticket's target. Response averages include all tickets; resolution and CSAT exclude open tickets (blank values). Delay charts exclude "None"; reasons and satisfaction scores are generated, not observed. Category maps directly to department in this simulation. No causal or employee performance conclusions are warranted. The name ServiceOps AI is a portfolio identity; this release does not include an AI model.

## Author

Faris Aloufi — Information Systems | Data Analytics | Business Intelligence

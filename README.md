# Enterprise Common Control Framework

**Can we tell the bank that every privileged account was reviewed?** Identity submitted three completed reviews. The directory lists five accounts. A contractor and an AI agent are missing.

This project follows a security GRC reviewer at Meridian AI, a fictional enterprise AI provider. The reviewer has to decide what the company can promise a new customer, which evidence can be reused and when to push back on an incomplete answer.

[Open the control library](https://justinrlew.github.io/enterprise-common-control-framework/) · [Watch the 36-second walkthrough](https://justinrlew.github.io/enterprise-common-control-framework/walkthrough.mp4) · [Read the decision memo](review.md)

![Control library showing the initial three of five access reviews](https://justinrlew.github.io/enterprise-common-control-framework/overview.png)

## Try the review

1. Open **IAM-004**. Switch from the initial submission to **Additional decisions**. Coverage reaches five of five, but the team still needs proof that agent A03 lost access.
2. Select **Retest with removal receipt**. The workpaper supports the correction. The original gap remains part of the audit history.
3. Open **AGT-004** and select **Risk & limits**. A user approved their own refund. Compare this decision with the missing records in the first case.
4. Search **AIR-002** and open **Test procedure** for the independent red team review. Export the selected record to inspect its owner, risk, expected evidence and test.

![Agent approval control with its risk appetite and escalation decision](https://justinrlew.github.io/enterprise-common-control-framework/limits.png)

## What the bank should hear

Hold the blanket assurance. One proposed commitment requires monthly tool reviews. The internal process runs quarterly. Daily activity logs can show what an agent did, but they cannot confirm that someone reviewed its unused permissions.

| Artifact | What you can check |
| --- | --- |
| [Control register CSV](https://justinrlew.github.io/enterprise-common-control-framework/controls.csv) | 132 activities across 33 domains, including 52 AI activities |
| [Risk limits](appetite.txt) | 12 business objectives with owners, tolerances and escalation actions |
| [Bank questionnaire CSV](https://justinrlew.github.io/enterprise-common-control-framework/bank.csv) | 180 generated requests across three service scopes |
| [Workpapers](review.md) | Access review, provider reliance, customer terms, refunds and stale feeds |
| [Method and sources](method.md) | Framework mapping rationale, test limitations, maturity and change control |
| [OSCAL example](https://justinrlew.github.io/enterprise-common-control-framework/oscal.json) | Minimal machine-readable catalog for exchange |
| [Automation](https://github.com/JustinRLew/enterprise-common-control-framework/actions) | Tests, browser exercise and static publishing |

**Scope.** Six worked reviews cover five automated checks and one manual design issue. The other 126 activities have test instructions and remain untested. All dates, controls, limits and records are illustrative. No live model, employer data, cloud access, real security assessment or certification is involved.

## Reproduce the case

Use Python 3.11–3.13. The catalog builder uses only the standard library.

```bash
python -m unittest -v
python build.py
python -m http.server 8000 --directory site --bind 127.0.0.1
```

Open [localhost](http://127.0.0.1:8000). To test a boundary, change the last monthly count in [evidence.json](evidence.json) from 3 to 1 and rebuild. The Q4 total falls from four days to two, exactly at the limit. Restore the original fixture before running the browser tests.

```mermaid
flowchart TD
  A[Control activities and risk limits] --> C[Python assessment rules]
  B[Synthetic case records] --> C
  C --> D[Review queue and retest]
  C --> E[CSV and OSCAL exports]
  C --> F[Bank scope review]
```

[build.py](build.py) creates the initial snapshot and two possible follow-ups. [intake.py](intake.py) generates the questionnaire from the initial snapshot. Changing the replay does not rewrite the bank export. [demo.py](demo.py) verifies filters, downloads and mobile width before capturing the screenshots and video.

The static site has no persistent workflow or identity checks. A production implementation would require authenticated source connectors, deduplication, independent reviewer access, restricted evidence storage, signed decisions and monitored collection failures. Keep real records out of this public example.

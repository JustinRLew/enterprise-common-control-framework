# Maintaining the framework

Meridian AI uses one catalog for common control objectives and specific activities. IDs stay stable when the wording changes. The operator listed in the register owns implementation. The risk owner decides how to address exposure within delegated authority. Security GRC challenges both.

## Read one control end to end

Start with RSK-IAM. A retained account could expose customer records. RAS-ID sets a quarterly maximum of zero unapproved privileged grants. IAM-004 checks the review process. Its coverage is a control indicator. A missing decision alone cannot establish how many unauthorized grants occurred. Confirm that separately against the grant log.

A risk owner reads each appetite record as a statement of intent. Meridian aims to achieve the stated objective, has the listed appetite for exposure and escalates when observed events exceed the quarterly maximum. Unknown measurements require investigation. The limits in this exercise are management assumptions. They do not come from an external standard.

| Parent objective | Activity | Independent test | Remaining uncertainty |
| --- | --- | --- | --- |
| Limit standing access | IAM-004 | Match signed decisions to inventory | Was the original roster complete? |
| Keep agent identities accountable | NHI-001 | Check sponsors against HR | Does the intake reject team aliases? |
| Bound delegated actions | AGT-004 | Compare each refund with prior approval | Could the same person control both IDs? |
| Protect evidence quality | AUD-003 | Sum missing days by quarter | Which downstream decisions depended on those feeds? |

### Assessment protocol

1. Freeze the period, system, relevant changes, exclusions and source of record. Obtain the source inventory independently of the review file.
2. Examine the design with the operator. Identify who acts, what triggers the action and what evidence would disprove success. Inspect the active configuration and walk through one case.
3. Check timestamps, time zones, distinct keys, rejected rows, totals and extraction filters. The demo uses pre-normalized records. Production ingestion must detect duplicate source keys before constructing dictionaries.
4. Test the full small population. For a larger manual population, define the sampling unit, frequency, reliance objective, expected deviations and selection rationale before drawing the sample. Keep targeted high-risk selections separate from representative testing.
5. Preserve omissions and observed failures separately. Escalate confirmed failures even if some data is missing. Record the limitation and avoid extrapolating outside scope. In the demo, a failed requirement takes display priority over missing data.
6. Ask the owner for corrective evidence, rerun the original procedure, then require a fresh period to establish sustained operation.

### Rating discipline

The five executable checks measure discrete conditions. Their design ratings are case assumptions. NHI-001 is a separate manual design observation. Supported means the limited check succeeded. Incomplete means records are missing. Failed means a tested condition was violated. Design gap identifies a missing safeguard. Untested means no workpaper exists.

Consider an activity key when its failure could directly breach a material commitment without another independent safeguard. Record the basis for each designation at scoping. For this pilot IAM-004 is a key hybrid detective review, AGT-004 is a key preventive requirement tested retrospectively, and AUD-003 is a key detective check over monitoring. The application cannot stop a real payment.

## Framework crosswalk

The CSV gives each activity a candidate NIST CSF 2.0 category based on its parent objective. Treat these as search aids. The examples below explain the narrower relationships. GRC must verify scope and gaps before reuse.

| Internal ID | External reference | Why it helps | What is missing |
| --- | --- | --- | --- |
| IAM-004 | CSF PR.AA-05 and SP 800-53 AC-2 | Reviews access decisions against identities | Provisioning and role enforcement need other evidence |
| AGT-004 | SP 800-53 AC-5 and AC-6, OWASP LLM06 | Separates financial approval from initiation and limits action | Verify actual authority and broker enforcement |
| AUD-003 | SP 800-53 CA-7 | Shows whether evidence collection is current | Monitoring strategy and response coverage |
| TPR-002 | CSF GV.SC and SP 800-53 SA-9 | Tests the period of external service assurance | Provider scope, exceptions and customer duties |
| AIR-002 | NIST AI RMF MEASURE and OWASP LLM01 | Requests independent assessment of instruction boundaries | The assessment result and corrective evidence |
| NHI-003 | OWASP ASI02 and bank term Assistant-NHI-003 | Tests whether tool privileges remain necessary | Bank requires a shorter interval |
| AIE-001 | NIST AI RMF MEASURE and OWASP LLM09 | Checks support for generated claims | Grounded text may still be incorrect |

All ten LLM and ten agentic risk IDs have at least one related activity. A tag means relevance only. Example control wording is original. The exercise makes no certification claim. For SOC 2, ISO 27001, ISO 42001, HIPAA and FedRAMP, obtain the actual reporting boundary, applicable criteria and source edition before approving mappings. An enterprise buyer alone does not establish scope.

## Change control and maturity

Propose a change in a pull request with the old and new text, owner, affected customers, tests, evidence, effective date and rollback. Obtain review from the operator and a separate GRC reviewer. Reassess open findings. Retire by preserving the old ID and successor link. Retain prior results under their original versions.

**Example change CR-17, proposed only.** Keep NHI-003 quarterly for general use. Add a monthly activity for the bank tenant if Legal accepts the commitment. Require a scheduler export and one complete cycle before confirming readiness. If no service-specific review is feasible, return to negotiation. Never silently shorten historical review intervals.

| Level | Evidence to move up |
| --- | --- |
| 1 Ad hoc | Identify an owner, scope and repeatable activity |
| 2 Documented | Demonstrate actual execution over an agreed period |
| 3 Operating | Reconcile ongoing monitoring against source records |
| 4 Monitored | Show repeated improvements and test missed detections |
| 5 Improving | Reconfirm the evidence as systems change |

Keep identity reviews at level 2 pending fresh performance. The missing sponsor validation also limits reliance on identity controls. Do not average away gaps by counting documented controls.

## Source register

- [NIST CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) for outcome categories.
- [NIST SP 800-53 Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) and [800-53A](https://csrc.nist.gov/pubs/sp/800/53/a/r5/final) for control and assessment concepts.
- [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) and [Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) for AI measurement and assurance.
- [OWASP LLM risks 2025](https://genai.owasp.org/llm-top-10/) and [Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) for risk identifiers.
- [OSCAL catalog model](https://pages.nist.gov/OSCAL/learn/concepts/layer/control/catalog/) for the minimal exchange example. Tests check IDs only. Validate against the recipient’s schema before importing.

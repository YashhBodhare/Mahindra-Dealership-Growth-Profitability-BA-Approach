# Business Requirements Document

Prepared by Yash Bodhare | 28 November 2026 | Version 1.0

**Status: proposed for business review.** The BRD consolidates the business need, scope, 14 existing candidate requirements, business rules, measurement basis and proposed acceptance conditions.

## Main documents

- [Business Requirements Document](Mahindra_Dealership_Business_Requirements_Document.docx)
- [Readable BRD](docs/business_requirements_document.md)
- [Proposed future-state design](../future-state/README.md)

The detailed scope remains the XUV 3XO enquiry-to-delivery process in one pilot operating unit. The illustrative four-outlet group scenario remains independent of the original 80-record sample. Detailed model and cost comparison belongs to Data Analysis; marketing proposals depend on validated findings.

## Registers

| Register | Purpose |
|---|---|
| [Candidate requirements](registers/candidate_requirements.csv) | Preserve all 14 canonical statements, IDs, source statuses and unagreed implementation priorities |
| [Requirements traceability](registers/requirements_traceability.csv) | Link sources, needs, gaps, process activities, rules, acceptance and review roles |
| [Scope boundaries](registers/scope_boundaries.csv) | Define the proposed business scope and separate workstreams |
| [Business acceptance](registers/business_acceptance.csv) | Seven proposed business conditions; no executed result |
| [Working rules](registers/business_rules.csv) | Preserve eight source-defined rules and their pending review conditions |
| [Success measures](registers/success_measures.csv) | Retain six baseline measures, review roles and unagreed targets |
| [Design assumptions](registers/design_assumptions.csv) | Preserve A01 to A07 and their open-question links |
| [Risks and dependencies](registers/risks_and_dependencies.csv) | Identify review needs, possible effects, responses and proposed reviewers |
| [Source register](registers/source_register.csv) | Exact paths, evidence status and BRD use |

Use the blank [requirements review record](templates/requirements_review.csv) to capture actual reviewer decisions. Names, authority, dates and outcomes remain unrecorded until the review occurs.

## Delivery and financial rule

The reference Delivered entry rule combines physical delivery and financial completeness. The proposed future-state separation remains open under A06. Resolve it with finance, sales, delivery and measurement owners before implementing a related status or report change.

The BRD does not approve a vendor, implementation priority, budget, schedule or measured improvement. Functional and technical specifications follow the agreed business scope and rules.

## Check and rebuild

From the project root:

```bash
python3 ba/business-requirements/scripts/validate_brd.py
```

To rebuild the report and registers with python-docx installed:

```bash
python3 ba/business-requirements/scripts/build_brd.py
```

The builder writes only the BRD deliverable and preserves prior sources. Source hashes are frozen; deliberate source refreshes require review. Render and inspect every Word page after a content change.

[Return to Business Analysis](../README.md)

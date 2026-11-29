# BA Step 2 Current State Process Analysis

Prepared by Yash Bodhare | 28 November 2026 | Version 1.0

**Status: document and reference maps prepared; stakeholder validation and current-process agreement pending.**

## Purpose

Establish how XUV 3XO enquiries progress to booking and delivery in one pilot operating unit serving Mumbai–Thane. Identify roles records handoffs and exceptions before selecting a process or system change. This continues the sequence set in BA Step 1.

The wider teaching context remains four outlets, 900 deliveries, ₹137.39 crore listed-price vehicle value, ₹8.19 crore contribution and ₹3.60 crore profit before tax over an illustrative three-month period. Official named-variant car prices are separate from assumed dealer earnings. The original 80-enquiry sample is independent of those group totals.

## Start here

- [Word analysis](Mahindra_BA_Step_02_Current_State_Process_Analysis.docx)
- [Readable analysis](docs/current_state_process_analysis.md)
- [Editable process maps](diagrams/Mahindra_BA_Step_02_Process_Maps.drawio)
- [Enquiry to booking SVG](diagrams/map_enquiry.svg)
- [Booking to delivery SVG](diagrams/map_delivery.svg)
- [Diagram guide](docs/diagram_guide.md)

OPP identifies a customer opportunity; P01 to P11 identify process activities. AS IS means current business practice. The reference maps await confirmation against actual practice. They are simple activity and decision flows; no formally validated BPMN or live Miro board is claimed.

## Working registers

| Register | Purpose |
|---|---|
| [Process steps](registers/process_steps.csv) | Actors triggers inputs outputs exception paths and sources |
| [Handoffs](registers/handoffs.csv) | Information and evidence passed between roles |
| [Evidence requests](registers/evidence_requests.csv) | Records required from each proposed provider |
| [Validation questions](registers/validation_questions.csv) | Carry Q01 to Q12 forward without inventing answers |
| [Gaps and hypotheses](registers/gaps_and_hypotheses.csv) | Separate observed sample patterns from possible causes |
| [Review status](registers/review_status.csv) | Five planned sessions with names dates and decisions still open |
| [Decisions](registers/decision_log.csv) | Preparation decisions and the unrecorded business approval |
| [Sources](registers/source_register.csv) | Exact project paths and evidence classifications |

## Cases and templates

The [case walkthroughs](data/case_walkthroughs.json) retain the original OPP004 OPP005 OPP007 and OPP016 source links. OPP005 needs handover reconciliation; OPP007 needs a task and current quotation terms; OPP016 shows why a future task does not resolve a missing initial attempt.

Use the [walkthrough template](templates/stakeholder_walkthrough.md) and [review decision template](templates/review_decisions.csv) when actual reviews occur. No staff statement meeting date or sign-off has been invented.

## Check and rebuild

From the project root:

```bash
python3 ba/step-02/scripts/validate_step_02.py
```

The validator uses the Python standard library. To regenerate the document diagrams and registers with python-docx and PyMuPDF installed:

```bash
python3 ba/step-02/scripts/build_step_02.py
```

Rebuilding does not change the original BDM sources or BA Step 1. Review rendered pages after any layout or content edit.

## Next decision

The process owners must confirm the maps and unresolved rules against actual records. Then analyze and prioritize the agreed gaps before producing the future process and proportionate requirements. Artifact preparation is complete; business validation is pending.

[Return to the BA workstream](../README.md)

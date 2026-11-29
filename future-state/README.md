# Future State Process Design

Prepared by Yash Bodhare | 28 November 2026 | Version 1.0

**Status: proposed for business review.** Candidate requirements, operating rules and implementation choices remain under review.

## Purpose

Define a proposed XUV 3XO enquiry-to-delivery process for one pilot operating unit serving Mumbai–Thane. The design addresses the five recorded gaps through clear ownership, next actions, current quotation terms, delivery evidence and exception review.

## Main deliverables

- [Future-state report](Mahindra_Dealership_Future_State_Process_Design.docx)
- [Readable analysis](docs/future_state_process_design.md)
- [Editable process maps](diagrams/Mahindra_Dealership_Future_State_Process_Maps.drawio)
- [Enquiry and customer-decision map](diagrams/future_enquiry.svg)
- [Booking and delivery map](diagrams/future_delivery.svg)

The maps use activities and decisions with role labels. F01 to F13 identify proposed activities; they are distinct from current-process P IDs and OPP customer records.

## Supporting registers

| Register | Coverage |
|---|---|
| [Future process](registers/future_process.csv) | Thirteen proposed activities with actors, triggers, evidence and traceability |
| [Gap to control](registers/gap_to_control.csv) | Five gaps linked to proposed controls and draft acceptance examples |
| [Exception decisions](registers/exception_decisions.csv) | Nine conditions covering permission, contact, buying plans, quotes, delivery and cancellation |
| [Requirements coverage](registers/requirements_coverage.csv) | All 14 candidate requirements mapped to proposed activities |
| [Ownership and handoffs](registers/ownership_and_handoffs.csv) | Proposed role responsibilities and evidence |
| [Data and controls](registers/data_and_control_requirements.csv) | Logical information needs; no schema migration performed |
| [Measurement plan](registers/measurement_plan.csv) | Six measures; targets and post-change actuals remain open |
| [Design assumptions](registers/design_assumptions.csv) | Seven review topics linked to the existing open questions |
| [Source register](registers/source_register.csv) | Exact paths, source uses and evidence status |

The [case walkthroughs](data/case_walkthroughs.json) explain proposed handling of OPP007, OPP005, OPP004 and OPP016 without editing source records. Use the blank [process review template](templates/process_review.csv) to record an actual review.

## Important design dependency

The reference Delivered rule combines physical delivery and complete finance inputs. The proposed design separates factual handover from financial completeness. Review this explicitly with finance and process owners under A06 before implementation; the earlier reference rule remains unchanged.

Detailed model and cost comparison remains in Data Analysis. Marketing proposals depend on validated findings. No deployment, executed acceptance test or measured benefit is recorded.

## Check and rebuild

From the project root:

```bash
python3 ba/future-state/scripts/validate_future_state.py
```

To rebuild with python-docx and PyMuPDF installed:

```bash
python3 ba/future-state/scripts/build_future_state.py
```

The builder writes only this deliverable. The source snapshot is frozen; deliberate source refreshes require review. Render and inspect every Word page after content changes.

[Return to Business Analysis](../README.md)

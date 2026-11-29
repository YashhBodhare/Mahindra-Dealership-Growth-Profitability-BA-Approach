# Gap Analysis and Requirements Discovery

Prepared by Yash Bodhare | 28 November 2026 | Version 1.1

**Status: discovery materials prepared; causes, requirements and implementation priorities await business validation.**

## Purpose

Link the five recorded process gaps to clear questions, candidate requirements and proposed acceptance examples. The BA focus remains the XUV 3XO enquiry-to-delivery process in one pilot unit serving Mumbai–Thane.

Detailed model-performance comparison and cost analysis belong in Data Analysis. Marketing proposals follow validated findings. The analytical requests define the scope for subsequent investigation. Campaign and future-process design depend on the relevant findings.

## Start here

- [Word analysis](Mahindra_BA_Step_03_Gap_Analysis_and_Requirements_Discovery.docx)
- [Readable analysis](docs/gap_analysis_and_requirements_discovery.md)
- [Workstream responsibilities](docs/workstream_decision.md)
- [Requirements discovery guide](docs/elicitation_guide.md)
- [Data Analysis and Marketing handoff](docs/workstream_handoff.md)

OPP is a customer purchase opportunity. P identifies a process step and G a gap. BR is a business requirement, SR a stakeholder need, FR a function and NFR a quality need. AC identifies a draft acceptance example, Q a question and RULE a working rule. These codes have different purposes.

## Working registers

| Register | What it provides |
|---|---|
| [Gap analysis](registers/gap_analysis.csv) | G01 to G05, source counts, competing explanations, owners and candidate needs |
| [Candidate requirements](registers/candidate_requirements.csv) | 14 proposed business, stakeholder, functional and quality needs with traceability |
| [Working rules](registers/business_rules.csv) | Eight source-defined rules and the parameters still to confirm |
| [Acceptance examples](registers/acceptance_examples.csv) | Ten proposed checks; no execution or UAT pass is recorded |
| [Validation questions](registers/validation_questions.csv) | Q01 to Q12 retained, Q13 to Q20 added, all open |
| [Analysis requests](registers/analysis_requests.csv) | DA01 to DA05 for the separate Data Analysis workstream |
| [Decisions](registers/decision_log.csv) | Scope boundaries and pending review decisions |
| [Sources](registers/source_register.csv) | Exact project paths, source uses and evidence status |

High and Medium indicate discovery urgency. They are not agreed implementation priorities. No candidate is marked approved.

## Evidence and templates

The original records still show five overdue bookings, four unattempted enquiries, seven missing tasks, twelve overdue tasks and five expired open quotations. These overlap: 33 flags relate to 26 opportunities. Their causes and financial loss remain unverified.

The [evidence snapshot](data/evidence_snapshot.json) contains four cases from the current-process analysis. Use the blank [findings template](templates/stakeholder_findings.csv) and [requirement review template](templates/requirement_review.csv) during real reviews. Review findings and acceptance results remain pending.

## Check and rebuild

From the project root:

```bash
python3 ba/step-03/scripts/validate_step_03.py
```

The validator uses the Python standard library. To rebuild the Word document and supporting registers with python-docx installed:

```bash
python3 ba/step-03/scripts/build_step_03.py
```

Rebuilding preserves the original commercial and current-process source records. The source snapshot guard identifies an unreviewed source change. Render and review all Word pages after a document edit.

## Next decision

Review the current process, resolve evidence and authority questions, agree the selected needs and acceptance criteria, then use relevant analytical findings to design the future process and formal requirements. The candidate requirements and business rules await review.

[Return to the BA workstream](../README.md)

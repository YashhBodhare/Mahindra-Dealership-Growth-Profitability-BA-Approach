# Business Analysis

**Current focus: User Acceptance Testing preparation.** The UAT plan and execution workbook contain 32 proposed cases with 96 test actions. They link the existing requirements and solution mapping to business scenarios, expected results, test data, readiness, defects and acceptance records. All execution results remain blank; a working tested solution and agreed baseline are required before business execution.

Prepared by Yash Bodhare. Updated 28 November 2026.

## Business context

The illustrative scenario covers four Mumbai–Thane outlets, 900 deliveries against a plan of 1,080 and ₹3.60 crore profit before tax over three months. Public ex-showroom price benchmarks are separate from assumed volumes and dealer earnings. The original 80-enquiry sample is independent of the group scenario.

The detailed process review covers XUV 3XO enquiries through booking and delivery in one pilot operating unit.

## Deliverables

| Document | Coverage | Review status |
|---|---|---|
| [Project initiation and scope](step-01/README.md) | Business need, financial context, scope and initial registers | Scope review pending |
| [Current-state process analysis](step-02/README.md) | Process analysis, two editable reference maps, activities, handoffs and evidence requests | Process-owner confirmation pending |
| [Gap analysis and requirements discovery](step-03/README.md) | Linked requirements, working rules, acceptance examples, discovery guide and analytical requests | Version 1.1; requirements review pending |
| [Future-state process design](future-state/README.md) | Two editable maps, 13 proposed activities, exception rules, ownership, controls and measurement plan | Version 1.0; proposed for business review |
| [Business Requirements Document](business-requirements/README.md) | Business need, scope, requirements, rules, measures, proposed acceptance, traceability and review record | Version 1.0; proposed for business review |
| [Functional Requirements Specification](functional-requirements/README.md) | Proposed behavior, logical data, exception controls, traceability, clarifications and review scenarios | Version 1.0; proposed for business and feasibility review |
| [System Requirements Specification](system-requirements/README.md) | System obligations, logical interface contracts, proposed access, measurable quality fit and verification evidence | Version 1.0; proposed for business and technical review |
| [Solution Mapping and Evaluation](solution-mapping/README.md) | Proposed changes, delivery alternatives, dependencies, source coverage and worked verification cases | Version 1.0; proposed for solution and feasibility review |
| [User Acceptance Testing](uat/README.md) | Business UAT plan, 32 cases, 96 actions, readiness, technical prerequisites, traceability and execution workbook | Version 1.0; prepared for review; all cases Not executed |

## Workstream responsibilities

Business Analysis defines the business need, investigates process gaps and documents requirements and acceptance criteria. Data Analysis covers detailed model comparison, costs and the factors affecting sales. Marketing uses validated customer and analytical findings to develop appropriate campaign proposals.

## Review requirements

Review the proposed change mapping, alternatives, BRD, future process, functional specification and SRS against actual practice and evidence. Resolve the 20 open questions and seven design assumptions, including the proposed separation of physical handover from financial completeness. Agree or revise the selected scope, requirements, rules, measures and acceptance conditions. Record review outcomes and implementation priorities. Resolve the six system decision topics and quality parameters before establishing a configuration or build baseline and executing acceptance.

The UAT case set is prepared for review. UAT17 and UAT21 retain unresolved rule expectations, and UAT31 needs agreed usability criteria. All 12 entry conditions and six technical prerequisite records are Not assessed. Named testers, execution dates and acceptance decisions remain unrecorded.

## Reference records

- [Project record](project_record.json)
- [Project status](project_record_snapshot.md)
- [BDM handoff](../bdm/step-04/docs/role_handoff.md)
- [CRM field dictionary](../bdm/step-03/docs/data_dictionary.csv)
- [Pilot brief](../bdm/step-04/docs/pilot_brief.md)

[Return to the project overview](../README.md)

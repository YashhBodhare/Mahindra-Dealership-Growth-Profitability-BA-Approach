# User Acceptance Testing

Prepared by Yash Bodhare | 28 November 2026 | Version 1.0

**Status: prepared for review; execution not started.** UAT planning follows the requirements and solution mapping work. Actual execution needs the agreed baseline, a working configured solution, relevant technical test evidence and a recorded entry decision.

- [UAT plan](Mahindra_Dealership_User_Acceptance_Testing_Plan.docx)
- [Test cases and execution workbook](Mahindra_Dealership_UAT_Test_Cases_and_Execution.xlsx)
- [Readable plan](docs/user_acceptance_testing_plan.md)
- [Thirty-two detailed case designs](registers/uat_test_cases.csv)
- [Ninety-six actions and expected results](registers/test_steps.csv)
- [Entry readiness](registers/entry_readiness.csv)
- [Technical prerequisite evidence](registers/technical_prerequisites.csv)
- [Test fixtures and reset rules](registers/test_fixtures.csv)
- [Requirements traceability](registers/requirements_traceability.csv)
- [System acceptance routes](registers/system_uat_coverage.csv)
- [Business acceptance coverage](registers/business_acceptance_coverage.csv)
- [Sources](registers/source_register.csv)

Use a separate workbook copy for each execution run. Record reviewed case versions, tester, build, environment, actual results, evidence and defect or exception references. Archive earlier failures and retests. Rebuilding creates a fresh planning template; preserve any completed run before regeneration.

All 32 cases are initially Not executed. UAT17 and UAT21 require rule decisions, and UAT31 requires agreed usability criteria. All 12 entry conditions and six technical prerequisites are Not assessed. The four technical quality areas of response, recovery, capacity and retention are prerequisite evidence rather than direct business test cases.

Validate from the repository root:

```bash
python3 ba/uat/scripts/validate_uat.py
```

Rebuild the plan and CSV designs with python-docx installed:

```bash
python3 ba/uat/scripts/build_uat.py
```

The workbook builder uses the bundled JavaScript artifact-tool runtime and the generated JSON design payload. See the repository reproduction guide. Source snapshots remain frozen until intentional evidence review. Render and inspect the plan and workbook after a content or layout change.

[Return to Business Analysis](../README.md)

# SWYNEX Task 01: Design Architecture

## Project scope
This is a simulated demo web deployment architecture for the SWYNEX Cloud Computing Internship task. It uses only the supplied fictional practice data and local validation. No real cloud account, production system, or customer data is used.

## Deliverables
- `architecture-diagram.png`: architecture diagram with identity, storage, and network boundaries.
- `architecture.mmd`: editable Mermaid source for the diagram.
- `input/`: unchanged copies of supplied input files.
- `output/validated-practice-data.csv`: validated copy of the 24-row practice dataset. The five original columns and values are preserved.
- `output/data-summary.json`: descriptive data summary.
- `output/validation-results.csv`: three validation cases with expected and observed results.
- `evidence/`: per-test evidence logs.
- `validate.py`: reproducible validation script.

## Tools
- Python 3
- pandas
- matplotlib (only needed to regenerate the diagram)
- CSV and JSON supplied by SWYNEX

## Setup
1. Install Python 3.
2. Open this folder in VS Code.
3. In the terminal run:
   `python -m pip install pandas matplotlib`
4. Run:
   `python validate.py`

## Input fields
The supplied data dictionary defines:
- `component`: fictional component value.
- `environment`: fictional environment value.
- `requests`: request count.
- `storage_gb`: storage in GB.
- `unit_cost`: unit cost. The source does not specify currency or billing period.

The source practice file contains 24 records and five fields. The working output preserves these fields without renaming or changing values.

## Assumptions and constraints
- Allowed `component` values are `compute`, `storage`, and `network`, based on the supplied practice data.
- Allowed `environment` values are `local` and `preview`, based on the supplied practice data.
- `requests`, `storage_gb`, and `unit_cost` must be numeric and non-negative.
- Required fields must not be blank.
- An empty dataset is rejected.
- No maximum storage or request threshold is assumed because the task files do not define one.
- `unit_cost` is retained as supplied. No currency, billing-period, or total-cost interpretation is invented.
- The identity provider, HTTPS gateway, private application service, private object storage, and monitoring are conceptual architecture components, not deployed services.

## Original-to-output workflow
1. Read `input/practice-data.csv` without editing the original.
2. Check exact column names and order.
3. Check required values, allowed categories, numeric types, and non-negative numeric values.
4. If validation passes, write `output/validated-practice-data.csv` with the same five columns.
5. Run three controlled tests: normal input, empty input, and a negative `requests` value.
6. Record expected result, observed result, pass/fail, and evidence path.

## Validation
See `output/validation-results.csv` and the corresponding files in `evidence/`. The negative and empty test cases are expected to be rejected by the validator. A test is marked PASS when the validator behaves as expected.

## Architecture explanation
- Identity boundary: a demo identity provider authenticates a user and issues a short-lived token. An application role grants least-privilege access.
- Network boundary: the demo VPC isolates the private application and storage services. Only the HTTPS entry point is public.
- Storage boundary: the object bucket is private. The application role receives scoped access. Logs record activity for review.
- Data workflow: supplied CSV is validated locally. The validated output and evidence represent the artifact that would be promoted in a simulated deployment.

## Limitations
- This is a design and local validation exercise, not a live deployment.
- No provider-specific configuration, live IAM policy, network ACL, encryption key, or cloud cost is configured.
- No currency or billing period is supplied for `unit_cost`.
- The supplied data describes fictional practice values only.

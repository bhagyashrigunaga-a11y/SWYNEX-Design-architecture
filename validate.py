import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "input" / "practice-data.csv"
OUTPUT = ROOT / "output"
EVIDENCE = ROOT / "evidence"
FIELDS = ["component", "environment", "requests", "storage_gb", "unit_cost"]
COMPONENTS = {"compute", "storage", "network"}
ENVIRONMENTS = {"local", "preview"}

def validate(df):
    errors = []
    if list(df.columns) != FIELDS:
        return ["Columns must exactly match: " + ", ".join(FIELDS)]
    if df.empty:
        return ["Input contains no records."]
    if df[FIELDS].isnull().any().any():
        errors.append("Missing values found in required fields.")
    if not set(df["component"].dropna()).issubset(COMPONENTS):
        errors.append("component must be compute, storage, or network.")
    if not set(df["environment"].dropna()).issubset(ENVIRONMENTS):
        errors.append("environment must be local or preview.")
    for col in ["requests", "storage_gb", "unit_cost"]:
        if not pd.api.types.is_numeric_dtype(df[col]):
            errors.append(f"{col} must be numeric.")
        elif (df[col].dropna() < 0).any():
            errors.append(f"{col} must be non-negative.")
    return errors

def main():
    OUTPUT.mkdir(exist_ok=True)
    EVIDENCE.mkdir(exist_ok=True)
    source = pd.read_csv(INPUT)
    normal = validate(source)
    if normal:
        raise SystemExit("Source validation failed: " + "; ".join(normal))
    source.to_csv(OUTPUT / "validated-practice-data.csv", index=False)

    empty_errors = validate(source.iloc[0:0].copy())
    invalid = source.copy()
    invalid.loc[0, "requests"] = -1
    invalid_errors = validate(invalid)

    tests = [
        ("T01", "Normal input", "PASS: 24 records and valid schema/values.",
         f"{'PASS' if not normal else 'FAIL'}: {len(source)} records; " + ("No validation errors." if not normal else "; ".join(normal)),
         not normal),
        ("T02", "Missing or empty input", "Reject empty dataset with a clear message.",
         "; ".join(empty_errors) if empty_errors else "Empty dataset accepted.",
         bool(empty_errors)),
        ("T03", "Constraint violation", "Reject negative requests value.",
         "; ".join(invalid_errors) if invalid_errors else "Negative requests accepted.",
         bool(invalid_errors)),
    ]
    rows = []
    for tid, name, expected, observed, ok in tests:
        result = "PASS" if ok else "FAIL"
        evidence_name = f"{tid}-" + {"T01":"normal","T02":"empty","T03":"constraint"}[tid] + ".txt"
        rows.append({"test_id":tid,"test_case":name,"expected":expected,
                     "observed":observed,"pass_fail":result,"evidence":f"evidence/{evidence_name}"})
        (EVIDENCE / evidence_name).write_text(
            f"{tid} - {name}\nExpected: {expected}\nObserved: {observed}\nResult: {result}\n",
            encoding="utf-8")
    pd.DataFrame(rows).to_csv(OUTPUT / "validation-results.csv", index=False)
    summary = {
        "record_count": int(len(source)),
        "field_count": int(len(source.columns)),
        "components": {str(k): int(v) for k,v in source.component.value_counts().to_dict().items()},
        "environments": {str(k): int(v) for k,v in source.environment.value_counts().to_dict().items()},
        "requests_range": [int(source.requests.min()), int(source.requests.max())],
        "storage_gb_range": [int(source.storage_gb.min()), int(source.storage_gb.max())],
        "unit_cost_range": [int(source.unit_cost.min()), int(source.unit_cost.max())],
        "note": "unit_cost has no currency or billing-period definition in the supplied dictionary."
    }
    (OUTPUT / "data-summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("Validation complete. See output/validation-results.csv and evidence/.")

if __name__ == "__main__":
    main()

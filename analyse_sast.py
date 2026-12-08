import pandas as pd

df = pd.read_csv("sast_audit_results.csv")

total = len(df)
promoted = (df["gc3_lifecycle_state"] == "promoted").sum()
hardening = (df["gc3_lifecycle_state"] == "hardening_item").sum()
disconfirmed = (df["gc3_lifecycle_state"] == "disconfirmed").sum()
actionable = promoted + hardening

print(f"Total triaged items: {total}")
print(f"Promoted findings: {promoted} | Hardening items: {hardening} | Disconfirmed: {disconfirmed}")
print(f"Actionable signal rate: {actionable / total:.1%} | Disconfirmed rate: {disconfirmed / total:.1%}")

print("\nActionable findings by severity:")
actionable_df = df[df["gc3_lifecycle_state"] != "disconfirmed"]
print(actionable_df["severity"].value_counts())

print("\nFindings by source module:")
print(df.groupby(["file", "gc3_lifecycle_state"]).size())
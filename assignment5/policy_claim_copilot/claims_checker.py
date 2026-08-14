"""
claims_checker.py - Claims Pre-Check

Converts form inputs into a structured text scenario,
then passes it to the RAG engine for assessment.
"""


def build_claim_scenario(claim_data):
    lines = ["CLAIM PRE-CHECK REQUEST", "=" * 40]
    fields = [
        ("diagnosis",        "Diagnosis / Condition"),
        ("treatment",        "Treatment / Procedure"),
        ("policy_start",     "Policy Start Date"),
        ("pre_existing",     "Pre-existing Conditions"),
        ("hospital_type",    "Hospital Type"),
        ("hospitalization",  "Hospitalization Type"),
        ("claim_amount",     "Estimated Claim Amount"),
        ("additional_info",  "Additional Notes"),
    ]
    for key, label in fields:
        value = str(claim_data.get(key, "")).strip()
        if value:
            lines.append(f"{label}: {value}")
    lines.append("=" * 40)
    lines.append(
        "\nPlease assess:\n"
        "1. Is this claim likely covered or excluded?\n"
        "2. Any waiting periods that apply?\n"
        "3. Any sub-limits or co-payment conditions?\n"
        "4. Documents needed for this claim\n"
        "5. Step-by-step submission process"
    )
    return "\n".join(lines)


def precheck_claim(rag_engine, claim_data):
    scenario = build_claim_scenario(claim_data)
    result = rag_engine.query(scenario, mode="claims")
    result["scenario"] = scenario
    return result


def extract_verdict(answer):
    text = answer.upper()
    if "LIKELY COVERED" in text:
        return "covered"
    if "LIKELY EXCLUDED" in text:
        return "excluded"
    if "UNCLEAR" in text or "VERIFY" in text:
        return "unclear"
    return "unknown"

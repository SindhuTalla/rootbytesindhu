import json
from datetime import datetime, timezone
from collections import Counter

INPUT_FILE = "data/evidence_intelligence.json"
OUTPUT_FILE = "data/classified_intelligence.json"

# Function 1: Load evidence intelligence
def load_evidence():

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Error: Evidence intelligence file not found.")
        raise SystemExit(1)

    except json.JSONDecodeError:
        print("Error: Invalid evidence JSON.")
        raise SystemExit(1)

# Function 2: Classify an evidence record
# Function 2: Classify an evidence record
def classify_evidence(record):

    # Rule 1: DNS lookup returned no records
    if record.get("evidence_value") == "no_records_found":

        record["confidence"] = "not_observed"

        record["classification_reason"] = (
            "No record was returned by this DNS lookup. "
            "This does not prove the record is absent everywhere "
            "or indicate a security vulnerability."
        )

    # Rule 2: Subdomain discovered through Certificate Transparency
    elif record.get("category") == "Subdomain":

          record["confidence"] = "verified_observation"

          record["classification_reason"] = (
               "The subdomain name is directly supported by Certificate "
               "Transparency data. Its current activity has not been verified."
    )

    # Rule 3: Other directly collected observations
    else:

        record["confidence"] = "verified_observation"

        record["classification_reason"] = (
            "This observation is directly supported by the collected source data."
        )

    return record

# Function 3: Classify all evidence records
def classify_all_evidence(evidence_records):

    classified_records = []

    for record in evidence_records:

        classified_record = classify_evidence(record)

        classified_records.append(classified_record)

    return classified_records

# Function 4: Save classified intelligence
# Function 4: Save classified intelligence
def save_classified_evidence(evidence_records):

    classification_summary = Counter(
        record["confidence"] for record in evidence_records
    )

    output = {
        "target_domain": "owasp.org",
        "classified_at": datetime.now(timezone.utc).isoformat(),
        "total_classified_records": len(evidence_records),
        "classification_summary": dict(classification_summary),
        "evidence": evidence_records
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print("\nClassified intelligence saved successfully!")
    print("Total classified records:", len(evidence_records))

# Main execution
def main():

    print("\nLoading evidence intelligence...")

    evidence_data = load_evidence()

    evidence_records = evidence_data.get("evidence", [])

    print("Evidence records loaded:", len(evidence_records))

    print("\nClassifying evidence...")

    classified_records = classify_all_evidence(evidence_records)
        # Generate classification summary
    classification_summary = Counter(
        record["confidence"] for record in classified_records
    )

    print("\n--- CLASSIFICATION SUMMARY ---")

    for label, count in classification_summary.items():
        print(f"{label}: {count}")

    save_classified_evidence(classified_records)


if __name__ == "__main__":
    main()

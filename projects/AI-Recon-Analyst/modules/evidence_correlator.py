import json
from datetime import datetime, timezone

DATA_DIR = "data/"

INPUT_FILE = "data/classified_intelligence.json"
OUTPUT_FILE = "data/correlated_intelligence.json"


# Function 1: Load classified intelligence
def load_classified_intelligence():

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Error: Classified intelligence file not found.")
        raise SystemExit(1)

    except json.JSONDecodeError:
        print("Error: Invalid classified intelligence JSON.")
        raise SystemExit(1)

# Function 2: Group evidence by observed value
def group_evidence_by_value(evidence_records):

    grouped_evidence = {}

    for record in evidence_records:

        value = record.get("evidence_value")

        if not isinstance(value, str) or not value:
            continue

        if value not in grouped_evidence:
            grouped_evidence[value] = []

        grouped_evidence[value].append(record)

    return grouped_evidence

# Function 3: Identify cross-category relationships
def identify_correlations(grouped_evidence):

    correlations = []

    for value, records in grouped_evidence.items():

        categories = sorted(set(
            record.get("category") for record in records
        ))

        if len(categories) > 1:

            correlations.append({
                "observed_value": value,
                "related_categories": categories,
                "number_of_observations": len(records),
                "relationship": "Same value observed across multiple categories",
                "verification_note": (
                     "Shared values indicate a data relationship, "
                     "not independent confirmation or a security vulnerability."
)
            })

    return correlations

# Function 4: Build correlation intelligence
def build_correlation_intelligence(evidence_records):

    grouped_evidence = group_evidence_by_value(evidence_records)

    correlations = identify_correlations(grouped_evidence)

    return {
        "total_evidence_records": len(evidence_records),
        "total_unique_values": len(grouped_evidence),
        "total_correlations": len(correlations),
        "correlations": correlations
    }

# Function 5: Save correlation intelligence
def save_correlation_intelligence(correlation_data):

    output = {
        "target_domain": "owasp.org",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "correlation_analysis": correlation_data
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print("\nCorrelation intelligence saved successfully!")
    print("Total evidence records:", correlation_data["total_evidence_records"])
    print("Unique values:", correlation_data["total_unique_values"])
    print("Correlations found:", correlation_data["total_correlations"])

# Main execution
def main():

    print("\nLoading classified intelligence...")

    intelligence = load_classified_intelligence()

    evidence_records = intelligence.get("evidence", [])

    print("Evidence records loaded:", len(evidence_records))

    print("\nBuilding evidence correlations...")

    correlation_data = build_correlation_intelligence(evidence_records)

    print("\n--- CORRELATION SUMMARY ---")
    print("Unique values:", correlation_data["total_unique_values"])
    print("Correlations found:", correlation_data["total_correlations"])

    save_correlation_intelligence(correlation_data)


if __name__ == "__main__":
    main()

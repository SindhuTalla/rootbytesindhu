
import json
from datetime import datetime, timezone

# Input and output files
INPUT_FILE = "data/owasp_ct_raw.json"
OUTPUT_FILE = "data/ct_intelligence.json"

DOMAIN = "owasp.org"


# Function 1: Load raw certificate data
def load_certificate_data():

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Error: CT raw data file not found.")
        raise SystemExit(1)

    except json.JSONDecodeError:
        print("Error: Invalid CT JSON data.")
        raise SystemExit(1)


# Function 2: Extract unique domain names
def extract_unique_domains(certificates):

    unique_domains = set()

    for certificate in certificates:

        names = certificate.get("name_value", "")

        for name in names.splitlines():

            domain = name.strip().lower()

            # Remove wildcard prefix
            if domain.startswith("*."):
                domain = domain[2:]

            # Keep only names belonging to the target domain
            if domain == DOMAIN or domain.endswith("." + DOMAIN):
                unique_domains.add(domain)

    return sorted(unique_domains)


# Function 3: Extract certificate metadata
def extract_certificate_metadata(certificates):

    metadata = []

    for certificate in certificates:

        metadata.append({
            "certificate_id": certificate.get("id"),
            "issuer_name": certificate.get("issuer_name"),
            "common_name": certificate.get("common_name"),
            "not_before": certificate.get("not_before"),
            "not_after": certificate.get("not_after")
        })

    return metadata


# Function 4: Save structured CT intelligence
def save_ct_intelligence(domains, metadata):

    intelligence = {
        "target_domain": DOMAIN,
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "total_certificate_records": len(metadata),
        "total_unique_domains": len(domains),
        "unique_domains": domains,
        "certificates": metadata
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(intelligence, file, indent=4)

    print("\nCT intelligence saved successfully!")


# Main execution
def main():

    certificates = load_certificate_data()

    print("Raw certificate records loaded:", len(certificates))

    domains = extract_unique_domains(certificates)

    metadata = extract_certificate_metadata(certificates)

    print("\nTotal unique domains:", len(domains))

    print("\n--- DISCOVERED DOMAINS ---")

    for domain in domains:
        print(domain)

    save_ct_intelligence(domains, metadata)


if __name__ == "__main__":
    main()

import json
from datetime import datetime, timezone

DNS_FILE = "data/dns_intelligence.json"
DOMAIN_FILE = "data/domain_intelligence.json"
OUTPUT_FILE = "data/infrastructure_intelligence.json"


# Function 1: Load collected intelligence
def load_json_file(file_path):

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print(f"Error: {file_path} not found.")
        raise SystemExit(1)

    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in {file_path}.")
        raise SystemExit(1)


# Function 2: Extract infrastructure information
def analyze_infrastructure(dns_data, domain_data):

    infrastructure = {
        "target_domain": domain_data.get("domain"),
        "ip_addresses": [],
        "mail_servers": [],
        "nameservers": [],
        "soa_records": []
    }

    # Extract IP addresses
    for record_type in ["A", "AAAA"]:
        records = dns_data.get(record_type, {}).get("records", [])
        infrastructure["ip_addresses"].extend(records)

    # Extract mail servers
    mx_records = dns_data.get("MX", {}).get("records", [])

    for record in mx_records:
        infrastructure["mail_servers"].append(record)

    # Extract nameservers from RDAP
    infrastructure["nameservers"] = domain_data.get(
        "nameservers", []
    )

    # Extract SOA information
    infrastructure["soa_records"] = dns_data.get(
        "SOA", {}
    ).get("records", [])

    # Remove duplicate IP addresses
    infrastructure["ip_addresses"] = sorted(
        set(infrastructure["ip_addresses"])
    )

    return infrastructure


# Function 3: Save infrastructure intelligence
def save_infrastructure(infrastructure):

    output = {
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "data_source": [
            "DNS Intelligence",
            "RDAP Domain Intelligence"
        ],
        "infrastructure": infrastructure
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print("\nInfrastructure intelligence saved successfully!")


# Main execution
def main():

    dns_data = load_json_file(DNS_FILE)
    domain_data = load_json_file(DOMAIN_FILE)

    infrastructure = analyze_infrastructure(
        dns_data, domain_data
    )

    print("\n--- PUBLIC INFRASTRUCTURE INTELLIGENCE ---")
    print(json.dumps(infrastructure, indent=4))

    save_infrastructure(infrastructure)


if __name__ == "__main__":
    main()

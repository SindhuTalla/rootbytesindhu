
import json
from datetime import datetime, timezone

INPUT_FILE = "data/ct_intelligence.json"
OUTPUT_FILE = "data/subdomain_intelligence.json"


# Function 1: Load CT intelligence
def load_ct_intelligence():

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Error: CT intelligence file not found.")
        raise SystemExit(1)

    except json.JSONDecodeError:
        print("Error: Invalid CT intelligence JSON.")
        raise SystemExit(1)


# Function 2: Build subdomain inventory
def build_subdomain_inventory(ct_data):

    target_domain = ct_data.get("target_domain", "")
    discovered_domains = ct_data.get("unique_domains", [])

    inventory = []

    for domain in discovered_domains:

        if domain == target_domain:
            continue

        inventory.append({
            "subdomain": domain,
            "discovery_source": "Certificate Transparency",
            "verification_status": "not_verified",
            "currently_active": "unknown"
        })

    return inventory


# Function 3: Save subdomain intelligence
def save_subdomain_intelligence(inventory):

    output = {
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "total_subdomains": len(inventory),
        "subdomains": inventory
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print("\nSubdomain intelligence saved successfully!")


# Main execution
def main():

    ct_data = load_ct_intelligence()

    inventory = build_subdomain_inventory(ct_data)

    print("\nTotal certificate-observed subdomains:", len(inventory))

    save_subdomain_intelligence(inventory)


if __name__ == "__main__":
    main()

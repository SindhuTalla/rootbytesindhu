
import json

# File paths
INPUT_FILE = "data/owasp_rdap_raw.json"
OUTPUT_FILE = "data/domain_intelligence.json"


# Function 1: Load raw RDAP JSON data
def load_rdap_data():
    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Error: RDAP input file not found.")
        raise SystemExit(1)

    except json.JSONDecodeError:
        print("Error: Invalid JSON format in RDAP file.")
        raise SystemExit(1)


# Function 2: Extract useful domain information
def extract_domain_info(rdap_data):

    domain_info = {
        "domain": rdap_data.get("ldhName"),
        "status": rdap_data.get("status", []),
        "nameservers": [
            ns.get("ldhName")
            for ns in rdap_data.get("nameservers", [])
        ]
    }

    # Extract registrar information
    registrar_name = None

    for entity in rdap_data.get("entities", []):
        if "registrar" in entity.get("roles", []):
            vcard = entity.get("vcardArray", [])

            if len(vcard) > 1:
                for field in vcard[1]:
                    if len(field) > 3 and field[0] == "fn":
                        registrar_name = field[3]

    domain_info["registrar"] = registrar_name

    # Extract important dates
    important_dates = {}

    for event in rdap_data.get("events", []):
        action = event.get("eventAction")

        if action in ["registration", "expiration"]:
            important_dates[action] = event.get("eventDate")

    domain_info["important_dates"] = important_dates

    return domain_info


# Function 3: Save clean domain intelligence
def save_domain_info(domain_info):

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(domain_info, file, indent=4)

    print("\nClean domain intelligence saved successfully!")


# Main execution
def main():

    rdap_data = load_rdap_data()

    print("RDAP JSON loaded successfully!")
    print("Domain:", rdap_data.get("ldhName"))

    domain_info = extract_domain_info(rdap_data)

    print("\n--- EXTRACTED DOMAIN INFORMATION ---")
    print(json.dumps(domain_info, indent=4))

    print("\nRegistrar:", domain_info["registrar"])

    print("\n--- IMPORTANT DATES ---")
    print(json.dumps(domain_info["important_dates"], indent=4))

    save_domain_info(domain_info)


if __name__ == "__main__":
    main()

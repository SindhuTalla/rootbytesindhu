import json
from datetime import datetime, timezone

INPUT_FILE = "data/dns_intelligence.json"
OUTPUT_FILE = "data/email_security_intelligence.json"

# Function 1: Load DNS intelligence
def load_dns_intelligence():

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Error: DNS intelligence file not found.")
        raise SystemExit(1)

    except json.JSONDecodeError:
        print("Error: Invalid DNS intelligence JSON.")
        raise SystemExit(1)
# Function 2: Analyze SPF policy
def analyze_spf(dns_data):

    txt_records = dns_data.get("TXT", {}).get("records", [])

    spf_record = None

    for record in txt_records:

        clean_record = record.strip('"')

        if clean_record.startswith("v=spf1"):
            spf_record = clean_record
            break

    if spf_record is None:
        return {
            "status": "not_found",
            "finding": "No SPF record found in the collected root TXT records."
        }

    return {
        "status": "found",
        "record": spf_record,
        "hard_fail_policy": spf_record.endswith("-all"),
        "soft_fail_policy": spf_record.endswith("~all")
    }

# Function 3: Analyze DMARC policy
def analyze_dmarc(dns_data):

    dmarc_records = dns_data.get("DMARC", {}).get("records", [])

    dmarc_record = None

    for record in dmarc_records:

        clean_record = record.strip('"')

        if clean_record.startswith("v=DMARC1"):
            dmarc_record = clean_record
            break

    if dmarc_record is None:
        return {
            "status": "not_found",
            "finding": "No DMARC record found."
        }

    policy = None

    for item in dmarc_record.split(";"):

        item = item.strip()

        if item.startswith("p="):
            policy = item.split("=", 1)[1]
            break

    return {
        "status": "found",
        "record": dmarc_record,
        "policy": policy,
        "aggregate_reports_configured": "rua=" in dmarc_record
    }

# Function 4: Analyze email security posture
def analyze_email_security(dns_data):

    return {
        "target_domain": "owasp.org",
        "SPF": analyze_spf(dns_data),
        "DMARC": analyze_dmarc(dns_data)
    }

# Function 5: Save email security intelligence
def save_email_security(analysis):

    output = {
        "analyzed_at": datetime.now(timezone.utc).isoformat(),
        "analysis": analysis
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print("\nEmail security intelligence saved successfully!")

# Main execution
def main():

    dns_data = load_dns_intelligence()

    analysis = analyze_email_security(dns_data)

    print("\n--- EMAIL SECURITY INTELLIGENCE ---")
    print(json.dumps(analysis, indent=4))

    save_email_security(analysis)


if __name__ == "__main__":
    main()

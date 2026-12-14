import json
from datetime import datetime, timezone

DATA_DIR = "data/"

OUTPUT_FILE = "data/evidence_intelligence.json"

# Function 1: Load intelligence data
def load_json_file(file_name):

    file_path = DATA_DIR + file_name

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print(f"Error: {file_name} not found.")
        raise SystemExit(1)

    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in {file_name}.")
        raise SystemExit(1)

# Function 2: Load all intelligence datasets
def load_all_intelligence():

    intelligence = {}

    files = {
        "domain": "domain_intelligence.json",
        "dns": "dns_intelligence.json",
        "certificates": "ct_intelligence.json",
        "subdomains": "subdomain_intelligence.json",
        "infrastructure": "infrastructure_intelligence.json",
        "email_security": "email_security_intelligence.json"
    }

    for category, file_name in files.items():

        print(f"Loading {category} intelligence...")

        intelligence[category] = load_json_file(file_name)

    return intelligence

# Function 3: Create a standardized evidence record
def create_evidence_record(category, observation, source_file, source_field, evidence_value):

    return {
        "category": category,
        "observation": observation,
        "source_file": source_file,
        "source_field": source_field,
        "evidence_value": evidence_value,
        "confidence": "not_assessed"
    }

# Function 4: Extract DNS evidence
# Function 4: Extract DNS evidence
def extract_dns_evidence(dns_data):

    evidence = []

    for record_type, record_data in dns_data.items():

        if not isinstance(record_data, dict):
            continue

        records = record_data.get("records", [])

        if record_data.get("status") == "no_records_found":

            evidence.append(
                create_evidence_record(
                    category="DNS",
                    observation=f"No {record_type} record returned by the DNS lookup",
                    source_file="dns_intelligence.json",
                    source_field=f"{record_type}.status",
                    evidence_value="no_records_found"
                )
            )

        for record in records:

            evidence_record = create_evidence_record(
                category="DNS",
                observation=f"{record_type} record observed",
                source_file="dns_intelligence.json",
                source_field=f"{record_type}.records",
                evidence_value=record
            )

            evidence.append(evidence_record)

    return evidence

# Function 5: Extract RDAP domain evidence
def extract_domain_evidence(domain_data):

    evidence = []

    # Extract registrar
    registrar = domain_data.get("registrar")

    if registrar:
        evidence.append(
            create_evidence_record(
                category="Domain",
                observation="Domain registrar identified",
                source_file="domain_intelligence.json",
                source_field="registrar",
                evidence_value=registrar
            )
        )

    # Extract nameservers
    for nameserver in domain_data.get("nameservers", []):

        evidence.append(
            create_evidence_record(
                category="Domain",
                observation="Nameserver observed in RDAP data",
                source_file="domain_intelligence.json",
                source_field="nameservers",
                evidence_value=nameserver
            )
        )

    # Extract domain status
    for status in domain_data.get("status", []):

        evidence.append(
            create_evidence_record(
                category="Domain",
                observation="Domain registration status observed",
                source_file="domain_intelligence.json",
                source_field="status",
                evidence_value=status
            )
        )

    return evidence

# Function 6: Extract Certificate Transparency evidence
def extract_ct_evidence(ct_data):

    evidence = []

    for domain in ct_data.get("unique_domains", []):

        evidence.append(
            create_evidence_record(
                category="Certificate Transparency",
                observation="Domain name observed in certificate transparency data",
                source_file="ct_intelligence.json",
                source_field="unique_domains",
                evidence_value=domain
            )
        )

    return evidence

# Function 7: Extract email security evidence
def extract_email_security_evidence(email_data):

    evidence = []

    analysis = email_data.get("analysis", {})

    # Extract SPF evidence
    spf_data = analysis.get("SPF", {})

    if spf_data.get("status") == "found":

        evidence.append(
            create_evidence_record(
                category="Email Security",
                observation="SPF policy observed",
                source_file="email_security_intelligence.json",
                source_field="analysis.SPF.record",
                evidence_value=spf_data.get("record")
            )
        )

    # Extract DMARC evidence
    dmarc_data = analysis.get("DMARC", {})

    if dmarc_data.get("status") == "found":

        evidence.append(
            create_evidence_record(
                category="Email Security",
                observation="DMARC policy observed",
                source_file="email_security_intelligence.json",
                source_field="analysis.DMARC.policy",
                evidence_value=dmarc_data.get("policy")
            )
        )

    return evidence

# Function 8: Extract subdomain evidence
def extract_subdomain_evidence(subdomain_data):

    evidence = []

    for item in subdomain_data.get("subdomains", []):

        evidence.append(
            create_evidence_record(
                category="Subdomain",
                observation="Subdomain observed in certificate transparency data",
                source_file="subdomain_intelligence.json",
                source_field="subdomains",
                evidence_value=item.get("subdomain")
            )
        )

    return evidence

# Function 9: Extract infrastructure evidence
def extract_infrastructure_evidence(infrastructure_data):

    evidence = []

    infrastructure = infrastructure_data.get("infrastructure", {})

    # Extract IP addresses
    for ip_address in infrastructure.get("ip_addresses", []):

        evidence.append(
            create_evidence_record(
                category="Infrastructure",
                observation="IP address observed in public DNS records",
                source_file="infrastructure_intelligence.json",
                source_field="infrastructure.ip_addresses",
                evidence_value=ip_address
            )
        )

    # Extract mail servers
    for mail_server in infrastructure.get("mail_servers", []):

        evidence.append(
            create_evidence_record(
                category="Infrastructure",
                observation="Mail server observed in public MX records",
                source_file="infrastructure_intelligence.json",
                source_field="infrastructure.mail_servers",
                evidence_value=mail_server
            )
        )

    # Extract nameservers
    for nameserver in infrastructure.get("nameservers", []):

        evidence.append(
            create_evidence_record(
                category="Infrastructure",
                observation="Nameserver observed in RDAP data",
                source_file="infrastructure_intelligence.json",
                source_field="infrastructure.nameservers",
                evidence_value=nameserver
            )
        )

    return evidence

# Function 10: Build master evidence collection
def build_evidence_collection(intelligence):

    evidence = []

    evidence.extend(
        extract_dns_evidence(intelligence["dns"])
    )

    evidence.extend(
        extract_domain_evidence(intelligence["domain"])
    )

    evidence.extend(
        extract_ct_evidence(intelligence["certificates"])
    )

    evidence.extend(
        extract_subdomain_evidence(intelligence["subdomains"])
    )

    evidence.extend(
        extract_email_security_evidence(intelligence["email_security"])
    )

    evidence.extend(
        extract_infrastructure_evidence(intelligence["infrastructure"])
    )

    return evidence

# Function 11: Save master evidence collection
def save_evidence_collection(evidence):

    output = {
        "target_domain": "owasp.org",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_evidence_records": len(evidence),
        "evidence": evidence
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print("\nEvidence collection saved successfully!")
    print("Total evidence records:", len(evidence))

# Main execution
def main():

    print("\nLoading all intelligence datasets...")

    intelligence = load_all_intelligence()

    print("\nBuilding master evidence collection...")

    evidence = build_evidence_collection(intelligence)

    print("\n--- EVIDENCE SUMMARY ---")
    print("Total evidence records:", len(evidence))

    save_evidence_collection(evidence)


if __name__ == "__main__":
    main()

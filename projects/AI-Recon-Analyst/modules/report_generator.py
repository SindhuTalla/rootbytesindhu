import json
import os
from datetime import datetime, timezone

DATA_DIR = "data/"
REPORT_DIR = "reports/"
OUTPUT_FILE = os.path.join(REPORT_DIR, "reconnaissance_report.md")

DATA_FILES = {
    "domain": "domain_intelligence.json",
    "dns": "dns_intelligence.json",
    "ct": "ct_intelligence.json",
    "subdomains": "subdomain_intelligence.json",
    "infrastructure": "infrastructure_intelligence.json",
    "email": "email_security_intelligence.json",
    "evidence": "classified_intelligence.json",
    "correlations": "correlated_intelligence.json",
    "ai": "ai_analysis.json"
}

def load_report_data():
    report_data = {}

    for category, filename in DATA_FILES.items():
        file_path = os.path.join(DATA_DIR, filename)

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                report_data[category] = json.load(file)

        except FileNotFoundError:
            print(f"Error: {filename} not found.")
            raise SystemExit(1)

        except json.JSONDecodeError:
            print(f"Error: Invalid JSON in {filename}.")
            raise SystemExit(1)

    print("All intelligence datasets loaded successfully!")
    return report_data

def build_executive_summary(data):
    domain = data["domain"].get("domain", "Unknown")
    ct_data = data["ct"]
    subdomain_data = data["subdomains"]
    evidence_data = data["evidence"]
    correlation_data = data["correlations"]["correlation_analysis"]

    summary = f"""
# AI Recon Analyst
## Passive Reconnaissance and Public DNS Intelligence Report

**Target Domain:** {domain}

**Report Generated:** {datetime.now(timezone.utc).isoformat()}

---

## 1. Executive Summary

This report presents a structured analysis of publicly available
domain, DNS, Certificate Transparency, infrastructure, and
email security information.

### Collection Overview

| Metric | Result |
|---|---:|
| Certificate Records | {ct_data.get("total_certificate_records", 0)} |
| Certificate-Observed Unique Domains | {ct_data.get("total_unique_domains", 0)} |
| Certificate-Observed Subdomains | {subdomain_data.get("total_subdomains", 0)} |
| Classified Evidence Records | {evidence_data.get("total_classified_records", 0)} |
| Evidence Correlations | {correlation_data.get("total_correlations", 0)} |

The findings represent observations from public data sources.
Certificate-observed subdomains are not assumed to be currently
active, and correlations do not establish independent verification
or the existence of vulnerabilities.
"""
    return summary

def build_domain_section(data):
    domain_info = data["domain"]

    registrar = domain_info.get("registrar") or "Not available"
    nameservers = domain_info.get("nameservers", [])
    statuses = domain_info.get("status", [])
    dates = domain_info.get("important_dates", {})

    section = f"""
---

## 2. Domain Information

| Attribute | Observed Value |
|---|---|
| Domain | {domain_info.get("domain", "Unknown")} |
| Registrar | {registrar} |

### Nameservers
"""

    if nameservers:
        for ns in nameservers:
            section += f"- `{ns}`\n"
    else:
        section += "- No nameservers recorded.\n"

    section += "\n### Domain Status\n"

    if statuses:
        for status in statuses:
            section += f"- `{status}`\n"
    else:
        section += "- No status information available.\n"

    section += "\n### Important Dates\n"

    for event, date in dates.items():
        section += f"- **{event.title()}:** {date}\n"

    return section

def build_dns_section(data):
    dns_data = data["dns"]

    section = """
---

## 3. DNS Intelligence

The following records were collected through DNS queries.

"""

    record_types = ["A", "AAAA", "MX", "NS", "TXT", "SOA", "CAA", "DMARC"]

    for record_type in record_types:
        record_data = dns_data.get(record_type, {})
        status = record_data.get("status", "not_available")
        records = record_data.get("records", [])

        section += f"\n### {record_type} Records\n"
        section += f"- **Collection status:** `{status}`\n"

        if record_data.get("ttl") is not None:
            section += f"- **TTL:** {record_data['ttl']} seconds\n"

        if records:
            for record in records:
                section += f"- `{record}`\n"
        elif status == "no_records_found":
            section += "- No records were returned by this lookup. This does not establish global absence.\n"
        else:
            section += "- No record values available in the collected dataset.\n"

    return section

def build_ct_section(data):
    ct_data = data["ct"]
    domains = ct_data.get("unique_domains", [])
    certificates = ct_data.get("certificates", [])

    section = f"""
---

## 4. Certificate Transparency Intelligence

Certificate Transparency logs provide publicly accessible records
of TLS certificate issuance.

### Collection Statistics

- **Certificate Records:** {ct_data.get("total_certificate_records", 0)}
- **Unique Domains:** {ct_data.get("total_unique_domains", 0)}

### Certificate-Observed Domains

"""

    for domain in domains:
        section += f"- `{domain}`\n"

    section += """
### Certificate Metadata

The collected dataset contains certificate metadata such as
certificate IDs, issuers, common names, and validity dates.

**Important:** Historical certificate records do not confirm
that a domain is currently active or reachable.
"""

    return section

def build_subdomain_section(data):
    subdomain_data = data["subdomains"]
    subdomains = subdomain_data.get("subdomains", [])

    section = f"""
---

## 5. Subdomain Intelligence

- **Total Certificate-Observed Subdomains:** {subdomain_data.get("total_subdomains", 0)}

The following names were identified through Certificate Transparency data.

| Subdomain | Discovery Source | Verification Status | Current Activity |
|---|---|---|---|
"""

    for item in subdomains:
        section += (
            f"| `{item.get('subdomain', 'Unknown')}` "
            f"| {item.get('discovery_source', 'Unknown')} "
            f"| {item.get('verification_status', 'Unknown')} "
            f"| {item.get('currently_active', 'Unknown')} |\n"
        )

    section += """
**Limitation:** These subdomains have not been actively checked.
Their current activity remains unknown.
"""

    return section

def build_infrastructure_section(data):
    infrastructure = data["infrastructure"].get("infrastructure", {})

    section = """
---

## 6. Public Infrastructure Intelligence

### IP Addresses
"""

    ip_addresses = infrastructure.get("ip_addresses", [])
    for ip in ip_addresses:
        section += f"- `{ip}`\n"

    if not ip_addresses:
        section += "- No IP addresses recorded.\n"

    section += "\n### Mail Servers\n"

    mail_servers = infrastructure.get("mail_servers", [])
    for server in mail_servers:
        section += f"- `{server}`\n"

    if not mail_servers:
        section += "- No mail servers recorded.\n"

    section += "\n### Nameservers\n"

    nameservers = infrastructure.get("nameservers", [])
    for server in nameservers:
        section += f"- `{server}`\n"

    if not nameservers:
        section += "- No nameservers recorded.\n"

    section += "\n### SOA Records\n"

    soa_records = infrastructure.get("soa_records", [])
    for record in soa_records:
        section += f"- `{record}`\n"

    if not soa_records:
        section += "- No SOA records recorded.\n"

    section += """
**Limitation:** These observations identify public DNS infrastructure.
They do not independently establish website hosting or backend architecture.
"""

    return section

def build_email_section(data):
    email_data = data["email"].get("analysis", {})
    spf = email_data.get("SPF", {})
    dmarc = email_data.get("DMARC", {})

    section = """
---

## 7. Email Security Intelligence

### SPF (Sender Policy Framework)

"""

    section += f"- **Status:** `{spf.get('status', 'unknown')}`\n"

    if spf.get("record"):
        section += f"- **Observed Record:** `{spf['record']}`\n"
        section += f"- **Hard Fail Policy:** `{spf.get('hard_fail_policy', 'not assessed')}`\n"

    section += "\n### DMARC (Domain-based Message Authentication, Reporting and Conformance)\n"
    section += f"- **Status:** `{dmarc.get('status', 'unknown')}`\n"

    if dmarc.get("record"):
        section += f"- **Observed Record:** `{dmarc['record']}`\n"
        section += f"- **Policy:** `{dmarc.get('policy', 'not identified')}`\n"
        section += f"- **Aggregate Reports Configured:** `{dmarc.get('aggregate_reports_configured', 'unknown')}`\n"

    section += """
### DKIM

DKIM selectors and records were not assessed in this collection.

**Limitation:** SPF and DMARC observations describe the collected DNS
configuration at the time of lookup. They do not establish the complete
effectiveness of email authentication.
"""

    return section

def build_evidence_section(data):
    evidence_data = data["evidence"]
    evidence = evidence_data.get("evidence", [])
    summary = evidence_data.get("classification_summary", {})

    section = f"""
---

## 8. Evidence Classification

Total Classified Evidence Records: {evidence_data.get("total_classified_records", 0)}

### Classification Summary

| Classification | Count |
|---|---:|
"""

    for classification, count in summary.items():
        section += f"| {classification} | {count} |\n"

    section += """
### Classification Definitions

- **Verified Observation:** Directly supported by collected source data.
- **Unverified Hypothesis:** A lead that requires further verification.
- **Not Observed:** The requested record was not returned by the lookup.

### Evidence Details

| Category | Observation | Confidence | Evidence Value |
|---|---|---|---|
"""

    for item in evidence:
        category = item.get("category", "Unknown")
        observation = item.get("observation", "Not available")
        confidence = item.get("confidence", "Not assessed")
        value = item.get("evidence_value", "Not available")

        section += (
            f"| {category} | {observation} "
            f"| {confidence} | `{value}` |\n"
        )

    return section

def build_correlation_section(data):
    correlation_data = data["correlations"].get(
        "correlation_analysis", {}
    )
    correlations = correlation_data.get("correlations", [])

    section = f"""
---

## 9. Evidence Correlation Analysis

| Metric | Count |
|---|---:|
| Total Evidence Records | {correlation_data.get('total_evidence_records', 0)} |
| Unique Evidence Values | {correlation_data.get('total_unique_values', 0)} |
| Identified Correlations | {correlation_data.get('total_correlations', 0)} |

### Identified Relationships

"""

    for index, item in enumerate(correlations, start=1):
        section += f"""
#### Correlation {index}

- **Observed Value:** `{item.get('observed_value', 'Unknown')}`
- **Related Categories:** {', '.join(item.get('related_categories', []))}
- **Number of Observations:** {item.get('number_of_observations', 0)}
- **Relationship:** {item.get('relationship', 'Not specified')}
- **Verification Note:** {item.get('verification_note', 'Not available')}

"""

    section += """
**Limitation:** Correlations identify shared values across datasets.
They do not represent independent confirmation or prove a vulnerability.
"""

    return section

def build_ai_section(data):
    ai_data = data["ai"]
    analysis = ai_data.get("analysis", "AI analysis unavailable.")
    model = ai_data.get("model", "Not specified")
    generated_at = ai_data.get("generated_at", "Unknown")

    section = f"""
---

## 10. AI-Powered Evidence Analysis

**AI Model:** `{model}`

**Analysis Generated:** {generated_at}

### Gemini Analysis

{analysis}

### Human Review Notes

The AI-generated analysis is an analytical aid and must not
be treated as independently verified security findings.

- Google MX records do not independently confirm Google Workspace usage.
- Cloudflare nameservers do not establish website hosting or the hosting
  location of registrar or DNS management portals.
- Certificate-observed subdomains are not confirmed active endpoints.
- SPF and DMARC were assessed; DKIM was not assessed.

All conclusions must be interpreted against the original collected evidence.
"""

    return section

def build_methodology_section():
    section = """
---

## 11. Methodology and Assessment Scope

### Data Sources and Techniques

| Technique | Purpose |
|---|---|
| RDAP | Domain registration information |
| DNS Queries | Public DNS record collection |
| Certificate Transparency | Historical certificate and domain discovery |
| Evidence Classification | Confidence-based evidence categorization |
| Evidence Correlation | Identification of shared values across datasets |
| Gemini API | AI-assisted evidence analysis |

### Scope

This project focuses on publicly available information and
non-intrusive reconnaissance.

### Activities Excluded

- Port scanning
- Vulnerability scanning
- Brute-force testing
- Exploitation
- Authentication testing
- Unauthorized access attempts

### Important Limitations

- Findings represent point-in-time observations.
- Public records may change over time.
- Certificate Transparency does not establish current availability.
- No active vulnerability assessment was performed.
- AI-generated interpretations require human review.

### Responsible Use

This project is an educational reconnaissance exercise.
Any further testing must be performed only with explicit
authorization from the asset owner.
"""
    return section

def generate_report(data):
    report = ""

    report += build_executive_summary(data)
    report += build_domain_section(data)
    report += build_dns_section(data)
    report += build_ct_section(data)
    report += build_subdomain_section(data)
    report += build_infrastructure_section(data)
    report += build_email_section(data)
    report += build_evidence_section(data)
    report += build_correlation_section(data)
    report += build_ai_section(data)
    report += build_methodology_section()

    return report

def save_report(report):
    os.makedirs(REPORT_DIR, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write(report)

    print("\nReport generated successfully!")
    print("Report location:", OUTPUT_FILE)

def main():
    print("\nStarting Report Generation...")

    print("\nLoading intelligence datasets...")
    report_data = load_report_data()

    print("\nBuilding report sections...")
    report = generate_report(report_data)

    print("\nSaving final report...")
    save_report(report)


if __name__ == "__main__":
    main()

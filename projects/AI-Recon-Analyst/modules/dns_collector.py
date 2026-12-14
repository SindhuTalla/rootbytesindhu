from datetime import datetime, timezone
import dns.resolver
import dns.exception
import json

# Target domain
DOMAIN = "owasp.org"
DMARC_DOMAIN = f"_dmarc.{DOMAIN}"


# DNS record types to investigate
RECORD_TYPES = ["A", "AAAA", "MX", "NS", "TXT", "SOA", "CAA"]

# Function: Collect DMARC policy
def collect_dmarc_record():

    print("\nCollecting DMARC policy...")

    return collect_dns_records(DMARC_DOMAIN, "TXT")
# Function 1: Collect a specific DNS record type
def collect_dns_records(domain, record_type):

    try:
        answers = dns.resolver.resolve(domain, record_type)

        results = []

        for answer in answers:
            results.append(str(answer))

        return {
            "record_type": record_type,
            "status": "success",
            "ttl": answers.rrset.ttl,
            "records": results
        }

    except dns.resolver.NoAnswer:
        return {
            "record_type": record_type,
            "status": "no_records_found",
            "records": []
        }

    except dns.resolver.NXDOMAIN:
        return {
            "record_type": record_type,
            "status": "domain_not_found",
            "records": []
        }

    except dns.resolver.LifetimeTimeout:
        return {
            "record_type": record_type,
            "status": "timeout",
            "records": []
        }

    except dns.resolver.NoNameservers:
        return {
            "record_type": record_type,
            "status": "no_nameservers",
            "records": []
        }

    except dns.exception.DNSException as error:
        return {
            "record_type": record_type,
            "status": "dns_error",
            "error": str(error),
            "records": []
        }


# Function 2: Collect all configured DNS record types
def collect_all_dns_records(domain):

    dns_data = {}

    for record_type in RECORD_TYPES:

        print(f"\nCollecting {record_type} records...")

        result = collect_dns_records(domain, record_type)

        dns_data[record_type] = result

    # Collect DMARC separately
    dns_data["DMARC"] = collect_dmarc_record()

    return dns_data
# Function 3: Save DNS intelligence
def save_dns_results(dns_data):

    output_file = "data/dns_intelligence.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(dns_data, file, indent=4)

    print("\nDNS intelligence saved successfully!")


# Main execution
def main():

    dns_data = collect_all_dns_records(DOMAIN)

    dns_data["collected_at"] = datetime.now(timezone.utc).isoformat()

    print("\n--- DNS INTELLIGENCE ---")
    print(json.dumps(dns_data, indent=4))

    save_dns_results(dns_data)


if __name__ == "__main__":
    main()

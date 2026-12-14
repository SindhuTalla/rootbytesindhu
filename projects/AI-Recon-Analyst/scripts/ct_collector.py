
import requests
import json
from datetime import datetime, timezone

# Target domain
DOMAIN = "owasp.org"

# Certificate Transparency search endpoint
CT_URL = "https://crt.sh/"

# Search parameters
PARAMS = {
    "q": f"%.{DOMAIN}",
    "output": "json"
}


# Function 1: Collect certificate records
def collect_certificates():

    try:
        response = requests.get(
            CT_URL,
            params=PARAMS,
            timeout=30,
            headers={"User-Agent": "AI-Recon-Analyst/1.0"}
        )

        response.raise_for_status()

        certificates = response.json()

        if not isinstance(certificates, list):
            print("Error: Unexpected response format.")
            return None

        return certificates

    except requests.exceptions.RequestException as error:
        print("Error collecting certificate data:", error)
        return None

    except ValueError:
        print("Error: crt.sh returned invalid JSON.")
        return None


# Function 2: Save raw certificate data
def save_certificate_data(certificates):

    output_file = "data/owasp_ct_raw.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(certificates, file, indent=4)

    print("\nCertificate data saved successfully!")


# Main execution
def main():

    print("\nStarting Certificate Transparency Collection...")

    certificates = collect_certificates()

    if certificates is None:
        print("Certificate collection could not be completed.")
        return

    print("\nTotal certificate records:", len(certificates))

    print("Collection time (UTC):",
          datetime.now(timezone.utc).isoformat())

    save_certificate_data(certificates)


if __name__ == "__main__":
    main()

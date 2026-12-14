import requests
import json

DOMAIN = "owasp.org"

RDAP_URL = f"https://rdap.org/domain/{DOMAIN}"

response = requests.get(RDAP_URL, timeout=15)

print("HTTP Status:", response.status_code)

if response.ok:
    data = response.json()
    with open("data/owasp_rdap_raw.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("\nRaw RDAP data saved successfully!")

    print("\n--- DOMAIN INTELLIGENCE ---")

    print("Domain:", data.get("ldhName", DOMAIN))
    print("\nRegistrar:")

    for entity in data.get("entities", []):
        if "registrar" in entity.get("roles", []):
            vcard = entity.get("vcardArray", [])

            if len(vcard) > 1:
                for field in vcard[1]:
                    if field[0] == "fn":
                        print(field[3])

    print("\nNameservers:")
    for ns in data.get("nameservers", []):
        print("-", ns.get("ldhName"))

    print("\nImportant Dates:")
    for event in data.get("events", []):
        if event.get("eventAction") in ["registration", "expiration"]:
            print(event.get("eventAction"), ":", event.get("eventDate"))

else:
    print("Unable to retrieve domain information.")

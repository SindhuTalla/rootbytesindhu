
# AI Recon Analyst
## Passive Reconnaissance and Public DNS Intelligence Report

**Target Domain:** owasp.org

**Report Generated:** 2026-12-14T05:15:54.817727+00:00

---

## 1. Executive Summary

This report presents a structured analysis of publicly available
domain, DNS, Certificate Transparency, infrastructure, and
email security information.

### Collection Overview

| Metric | Result |
|---|---:|
| Certificate Records | 1479 |
| Certificate-Observed Unique Domains | 45 |
| Certificate-Observed Subdomains | 44 |
| Classified Evidence Records | 130 |
| Evidence Correlations | 53 |

The findings represent observations from public data sources.
Certificate-observed subdomains are not assumed to be currently
active, and correlations do not establish independent verification
or the existence of vulnerabilities.

---

## 2. Domain Information

| Attribute | Observed Value |
|---|---|
| Domain | owasp.org |
| Registrar | GoDaddy.com, LLC |

### Nameservers
- `fay.ns.cloudflare.com`
- `west.ns.cloudflare.com`

### Domain Status
- `client delete prohibited`
- `client renew prohibited`
- `client transfer prohibited`
- `client update prohibited`

### Important Dates
- **Expiration:** 2031-09-21T17:00:36Z
- **Registration:** 2001-09-21T17:00:36.719Z

---

## 3. DNS Intelligence

The following records were collected through DNS queries.


### A Records
- **Collection status:** `success`
- **TTL:** 5 seconds
- `216.150.16.129`
- `216.150.1.129`

### AAAA Records
- **Collection status:** `no_records_found`
- No records were returned by this lookup. This does not establish global absence.

### MX Records
- **Collection status:** `success`
- **TTL:** 5 seconds
- `5 alt1.aspmx.l.google.com.`
- `5 alt2.aspmx.l.google.com.`
- `1 aspmx.l.google.com.`
- `10 alt3.aspmx.l.google.com.`
- `10 alt4.aspmx.l.google.com.`

### NS Records
- **Collection status:** `success`
- **TTL:** 5 seconds
- `west.ns.cloudflare.com.`
- `fay.ns.cloudflare.com.`

### TXT Records
- **Collection status:** `success`
- **TTL:** 300 seconds
- `"[REDACTED]"`
- `"[REDACTED]"`
- `"[REDACTED]"`
- `"[REDACTED]"`
- `"[REDACTED]"`
- `"v=spf1 include:_spf.google.com include:servers.mcsv.net include:amazonses.com -all"`
- `"MS=ms73859685"`
- `"RrGYbfHtHhF55ld5k5Rw87iuBu7wAWOX4GR9zffrTh4="`
- `"[REDACTED]"`
- `"[REDACTED]"`

### SOA Records
- **Collection status:** `success`
- **TTL:** 5 seconds
- `fay.ns.cloudflare.com. dns.cloudflare.com. 2422333105 10000 2400 604800 1800`

### CAA Records
- **Collection status:** `no_records_found`
- No records were returned by this lookup. This does not establish global absence.

### DMARC Records
- **Collection status:** `success`
- **TTL:** 5 seconds
- `"v=DMARC1; p=quarantine; rua=mailto:[REDACTED]"`

---

## 4. Certificate Transparency Intelligence

Certificate Transparency logs provide publicly accessible records
of TLS certificate issuance.

### Collection Statistics

- **Certificate Records:** 1479
- **Unique Domains:** 45

### Certificate-Observed Domains

- `admin.owasp.org`
- `aghast.owasp.org`
- `austin.owasp.org`
- `blt.owasp.org`
- `cheatsheetseries.owasp.org`
- `cheesemonkey.owasp.org`
- `cloud.owasp.org`
- `contact.owasp.org`
- `copi.owasp.org`
- `cornucopia.owasp.org`
- `ctf.owasp.org`
- `dev.owasp.org`
- `discourse.owasp.org`
- `docs.owasp.org`
- `dsandbox.owasp.org`
- `dsomm.owasp.org`
- `genai.owasp.org`
- `giving.owasp.org`
- `haroldtest.owasp.org`
- `kerala.owasp.org`
- `lists.owasp.org`
- `llm.owasp.org`
- `mu.owasp.org`
- `name-virt-host.owasp.org`
- `nest.owasp.org`
- `new-wiki.owasp.org`
- `ocms.owasp.org`
- `owasp.org`
- `pce.dev.owasp.org`
- `prodsec.owasp.org`
- `projectsummit.owasp.org`
- `secureflag.owasp.org`
- `support.docs.owasp.org`
- `support.owasp.org`
- `talk.owasp.org`
- `tempcali.owasp.org`
- `tsd.owasp.org`
- `update-wiki.owasp.org`
- `videos.owasp.org`
- `wiki.owasp.org`
- `www.lists.owasp.org`
- `www.ocms.owasp.org`
- `www.owasp.org`
- `www.projectsummit.owasp.org`
- `www2.owasp.org`

### Certificate Metadata

The collected dataset contains certificate metadata such as
certificate IDs, issuers, common names, and validity dates.

**Important:** Historical certificate records do not confirm
that a domain is currently active or reachable.

---

## 5. Subdomain Intelligence

- **Total Certificate-Observed Subdomains:** 44

The following names were identified through Certificate Transparency data.

| Subdomain | Discovery Source | Verification Status | Current Activity |
|---|---|---|---|
| `admin.owasp.org` | Certificate Transparency | not_verified | unknown |
| `aghast.owasp.org` | Certificate Transparency | not_verified | unknown |
| `austin.owasp.org` | Certificate Transparency | not_verified | unknown |
| `blt.owasp.org` | Certificate Transparency | not_verified | unknown |
| `cheatsheetseries.owasp.org` | Certificate Transparency | not_verified | unknown |
| `cheesemonkey.owasp.org` | Certificate Transparency | not_verified | unknown |
| `cloud.owasp.org` | Certificate Transparency | not_verified | unknown |
| `contact.owasp.org` | Certificate Transparency | not_verified | unknown |
| `copi.owasp.org` | Certificate Transparency | not_verified | unknown |
| `cornucopia.owasp.org` | Certificate Transparency | not_verified | unknown |
| `ctf.owasp.org` | Certificate Transparency | not_verified | unknown |
| `dev.owasp.org` | Certificate Transparency | not_verified | unknown |
| `discourse.owasp.org` | Certificate Transparency | not_verified | unknown |
| `docs.owasp.org` | Certificate Transparency | not_verified | unknown |
| `dsandbox.owasp.org` | Certificate Transparency | not_verified | unknown |
| `dsomm.owasp.org` | Certificate Transparency | not_verified | unknown |
| `genai.owasp.org` | Certificate Transparency | not_verified | unknown |
| `giving.owasp.org` | Certificate Transparency | not_verified | unknown |
| `haroldtest.owasp.org` | Certificate Transparency | not_verified | unknown |
| `kerala.owasp.org` | Certificate Transparency | not_verified | unknown |
| `lists.owasp.org` | Certificate Transparency | not_verified | unknown |
| `llm.owasp.org` | Certificate Transparency | not_verified | unknown |
| `mu.owasp.org` | Certificate Transparency | not_verified | unknown |
| `name-virt-host.owasp.org` | Certificate Transparency | not_verified | unknown |
| `nest.owasp.org` | Certificate Transparency | not_verified | unknown |
| `new-wiki.owasp.org` | Certificate Transparency | not_verified | unknown |
| `ocms.owasp.org` | Certificate Transparency | not_verified | unknown |
| `pce.dev.owasp.org` | Certificate Transparency | not_verified | unknown |
| `prodsec.owasp.org` | Certificate Transparency | not_verified | unknown |
| `projectsummit.owasp.org` | Certificate Transparency | not_verified | unknown |
| `secureflag.owasp.org` | Certificate Transparency | not_verified | unknown |
| `support.docs.owasp.org` | Certificate Transparency | not_verified | unknown |
| `support.owasp.org` | Certificate Transparency | not_verified | unknown |
| `talk.owasp.org` | Certificate Transparency | not_verified | unknown |
| `tempcali.owasp.org` | Certificate Transparency | not_verified | unknown |
| `tsd.owasp.org` | Certificate Transparency | not_verified | unknown |
| `update-wiki.owasp.org` | Certificate Transparency | not_verified | unknown |
| `videos.owasp.org` | Certificate Transparency | not_verified | unknown |
| `wiki.owasp.org` | Certificate Transparency | not_verified | unknown |
| `www.lists.owasp.org` | Certificate Transparency | not_verified | unknown |
| `www.ocms.owasp.org` | Certificate Transparency | not_verified | unknown |
| `www.owasp.org` | Certificate Transparency | not_verified | unknown |
| `www.projectsummit.owasp.org` | Certificate Transparency | not_verified | unknown |
| `www2.owasp.org` | Certificate Transparency | not_verified | unknown |

**Limitation:** These subdomains have not been actively checked.
Their current activity remains unknown.

---

## 6. Public Infrastructure Intelligence

### IP Addresses
- `216.150.1.129`
- `216.150.16.129`

### Mail Servers
- `5 alt1.aspmx.l.google.com.`
- `5 alt2.aspmx.l.google.com.`
- `1 aspmx.l.google.com.`
- `10 alt3.aspmx.l.google.com.`
- `10 alt4.aspmx.l.google.com.`

### Nameservers
- `fay.ns.cloudflare.com`
- `west.ns.cloudflare.com`

### SOA Records
- `fay.ns.cloudflare.com. dns.cloudflare.com. 2422333105 10000 2400 604800 1800`

**Limitation:** These observations identify public DNS infrastructure.
They do not independently establish website hosting or backend architecture.

---

## 7. Email Security Intelligence

### SPF (Sender Policy Framework)

- **Status:** `found`
- **Observed Record:** `v=spf1 include:_spf.google.com include:servers.mcsv.net include:amazonses.com -all`
- **Hard Fail Policy:** `True`

### DMARC (Domain-based Message Authentication, Reporting and Conformance)
- **Status:** `found`
- **Observed Record:** `v=DMARC1; p=quarantine; rua=mailto:[REDACTED]
- **Policy:** `quarantine`
- **Aggregate Reports Configured:** `True`

### DKIM

DKIM selectors and records were not assessed in this collection.

**Limitation:** SPF and DMARC observations describe the collected DNS
configuration at the time of lookup. They do not establish the complete
effectiveness of email authentication.

---

## 8. Evidence Classification

Total Classified Evidence Records: 130

### Classification Summary

| Classification | Count |
|---|---:|
| verified_observation | 128 |
| not_observed | 2 |

### Classification Definitions

- **Verified Observation:** Directly supported by collected source data.
- **Unverified Hypothesis:** A lead that requires further verification.
- **Not Observed:** The requested record was not returned by the lookup.

### Evidence Details

| Category | Observation | Confidence | Evidence Value |
|---|---|---|---|
| DNS | A record observed | verified_observation | `216.150.16.129` |
| DNS | A record observed | verified_observation | `216.150.1.129` |
| DNS | No AAAA record returned by the DNS lookup | not_observed | `no_records_found` |
| DNS | MX record observed | verified_observation | `5 alt1.aspmx.l.google.com.` |
| DNS | MX record observed | verified_observation | `5 alt2.aspmx.l.google.com.` |
| DNS | MX record observed | verified_observation | `1 aspmx.l.google.com.` |
| DNS | MX record observed | verified_observation | `10 alt3.aspmx.l.google.com.` |
| DNS | MX record observed | verified_observation | `10 alt4.aspmx.l.google.com.` |
| DNS | NS record observed | verified_observation | `west.ns.cloudflare.com.` |
| DNS | NS record observed | verified_observation | `fay.ns.cloudflare.com.` |
| DNS | TXT record observed | verified_observation | `"[REDACTED]"` |
| DNS | TXT record observed | verified_observation | `"[REDACTED]"` |
| DNS | TXT record observed | verified_observation | `"[REDACTED]"` |
| DNS | TXT record observed | verified_observation | `"[REDACTED]"` |
| DNS | TXT record observed | verified_observation | `"[REDACTED]"` |
| DNS | TXT record observed | verified_observation | `"v=spf1 include:_spf.google.com include:servers.mcsv.net include:amazonses.com -all"` |
| DNS | TXT record observed | verified_observation | `"MS=ms73859685"` |
| DNS | TXT record observed | verified_observation | `"RrGYbfHtHhF55ld5k5Rw87iuBu7wAWOX4GR9zffrTh4="` |
| DNS | TXT record observed | verified_observation | `"[REDACTED]"` |
| DNS | TXT record observed | verified_observation | `"[REDACTED]"` |
| DNS | SOA record observed | verified_observation | `fay.ns.cloudflare.com. dns.cloudflare.com. 2422333105 10000 2400 604800 1800` |
| DNS | No CAA record returned by the DNS lookup | not_observed | `no_records_found` |
| DNS | DMARC record observed | verified_observation | `"v=DMARC1; p=quarantine; rua=mailto:[REDACTED]"` |
| Domain | Domain registrar identified | verified_observation | `GoDaddy.com, LLC` |
| Domain | Nameserver observed in RDAP data | verified_observation | `fay.ns.cloudflare.com` |
| Domain | Nameserver observed in RDAP data | verified_observation | `west.ns.cloudflare.com` |
| Domain | Domain registration status observed | verified_observation | `client delete prohibited` |
| Domain | Domain registration status observed | verified_observation | `client renew prohibited` |
| Domain | Domain registration status observed | verified_observation | `client transfer prohibited` |
| Domain | Domain registration status observed | verified_observation | `client update prohibited` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `admin.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `aghast.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `austin.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `blt.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `cheatsheetseries.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `cheesemonkey.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `cloud.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `contact.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `copi.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `cornucopia.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `ctf.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `dev.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `discourse.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `docs.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `dsandbox.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `dsomm.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `genai.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `giving.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `haroldtest.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `kerala.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `lists.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `llm.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `mu.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `name-virt-host.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `nest.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `new-wiki.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `ocms.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `pce.dev.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `prodsec.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `projectsummit.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `secureflag.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `support.docs.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `support.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `talk.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `tempcali.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `tsd.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `update-wiki.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `videos.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `wiki.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `www.lists.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `www.ocms.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `www.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `www.projectsummit.owasp.org` |
| Certificate Transparency | Domain name observed in certificate transparency data | verified_observation | `www2.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `admin.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `aghast.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `austin.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `blt.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `cheatsheetseries.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `cheesemonkey.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `cloud.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `contact.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `copi.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `cornucopia.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `ctf.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `dev.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `discourse.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `docs.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `dsandbox.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `dsomm.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `genai.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `giving.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `haroldtest.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `kerala.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `lists.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `llm.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `mu.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `name-virt-host.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `nest.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `new-wiki.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `ocms.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `pce.dev.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `prodsec.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `projectsummit.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `secureflag.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `support.docs.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `support.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `talk.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `tempcali.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `tsd.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `update-wiki.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `videos.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `wiki.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `www.lists.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `www.ocms.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `www.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `www.projectsummit.owasp.org` |
| Subdomain | Subdomain observed in certificate transparency data | verified_observation | `www2.owasp.org` |
| Email Security | SPF policy observed | verified_observation | `v=spf1 include:_spf.google.com include:servers.mcsv.net include:amazonses.com -all` |
| Email Security | DMARC policy observed | verified_observation | `quarantine` |
| Infrastructure | IP address observed in public DNS records | verified_observation | `216.150.1.129` |
| Infrastructure | IP address observed in public DNS records | verified_observation | `216.150.16.129` |
| Infrastructure | Mail server observed in public MX records | verified_observation | `5 alt1.aspmx.l.google.com.` |
| Infrastructure | Mail server observed in public MX records | verified_observation | `5 alt2.aspmx.l.google.com.` |
| Infrastructure | Mail server observed in public MX records | verified_observation | `1 aspmx.l.google.com.` |
| Infrastructure | Mail server observed in public MX records | verified_observation | `10 alt3.aspmx.l.google.com.` |
| Infrastructure | Mail server observed in public MX records | verified_observation | `10 alt4.aspmx.l.google.com.` |
| Infrastructure | Nameserver observed in RDAP data | verified_observation | `fay.ns.cloudflare.com` |
| Infrastructure | Nameserver observed in RDAP data | verified_observation | `west.ns.cloudflare.com` |

---

## 9. Evidence Correlation Analysis

| Metric | Count |
|---|---:|
| Total Evidence Records | 130 |
| Unique Evidence Values | 76 |
| Identified Correlations | 53 |

### Identified Relationships


#### Correlation 1

- **Observed Value:** `216.150.16.129`
- **Related Categories:** DNS, Infrastructure
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 2

- **Observed Value:** `216.150.1.129`
- **Related Categories:** DNS, Infrastructure
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 3

- **Observed Value:** `5 alt1.aspmx.l.google.com.`
- **Related Categories:** DNS, Infrastructure
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 4

- **Observed Value:** `5 alt2.aspmx.l.google.com.`
- **Related Categories:** DNS, Infrastructure
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 5

- **Observed Value:** `1 aspmx.l.google.com.`
- **Related Categories:** DNS, Infrastructure
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 6

- **Observed Value:** `10 alt3.aspmx.l.google.com.`
- **Related Categories:** DNS, Infrastructure
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 7

- **Observed Value:** `10 alt4.aspmx.l.google.com.`
- **Related Categories:** DNS, Infrastructure
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 8

- **Observed Value:** `fay.ns.cloudflare.com`
- **Related Categories:** Domain, Infrastructure
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 9

- **Observed Value:** `west.ns.cloudflare.com`
- **Related Categories:** Domain, Infrastructure
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 10

- **Observed Value:** `admin.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 11

- **Observed Value:** `aghast.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 12

- **Observed Value:** `austin.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 13

- **Observed Value:** `blt.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 14

- **Observed Value:** `cheatsheetseries.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 15

- **Observed Value:** `cheesemonkey.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 16

- **Observed Value:** `cloud.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 17

- **Observed Value:** `contact.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 18

- **Observed Value:** `copi.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 19

- **Observed Value:** `cornucopia.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 20

- **Observed Value:** `ctf.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 21

- **Observed Value:** `dev.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 22

- **Observed Value:** `discourse.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 23

- **Observed Value:** `docs.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 24

- **Observed Value:** `dsandbox.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 25

- **Observed Value:** `dsomm.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 26

- **Observed Value:** `genai.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 27

- **Observed Value:** `giving.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 28

- **Observed Value:** `haroldtest.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 29

- **Observed Value:** `kerala.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 30

- **Observed Value:** `lists.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 31

- **Observed Value:** `llm.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 32

- **Observed Value:** `mu.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 33

- **Observed Value:** `name-virt-host.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 34

- **Observed Value:** `nest.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 35

- **Observed Value:** `new-wiki.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 36

- **Observed Value:** `ocms.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 37

- **Observed Value:** `pce.dev.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 38

- **Observed Value:** `prodsec.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 39

- **Observed Value:** `projectsummit.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 40

- **Observed Value:** `secureflag.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 41

- **Observed Value:** `support.docs.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 42

- **Observed Value:** `support.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 43

- **Observed Value:** `talk.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 44

- **Observed Value:** `tempcali.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 45

- **Observed Value:** `tsd.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 46

- **Observed Value:** `update-wiki.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 47

- **Observed Value:** `videos.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 48

- **Observed Value:** `wiki.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 49

- **Observed Value:** `www.lists.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 50

- **Observed Value:** `www.ocms.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 51

- **Observed Value:** `www.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 52

- **Observed Value:** `www.projectsummit.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


#### Correlation 53

- **Observed Value:** `www2.owasp.org`
- **Related Categories:** Certificate Transparency, Subdomain
- **Number of Observations:** 2
- **Relationship:** Same value observed across multiple categories
- **Verification Note:** Shared values indicate a data relationship, not independent confirmation or a security vulnerability.


**Limitation:** Correlations identify shared values across datasets.
They do not represent independent confirmation or prove a vulnerability.

---

## 10. AI-Powered Evidence Analysis

**AI Model:** `gemini-3.5-flash-lite`

**Analysis Generated:** 2026-12-14T05:15:04.179178+00:00

### Gemini Analysis

### 1. Executive Summary
This report analyzes public reconnaissance evidence generated for the target domain `owasp.org` on 2026-12-14T05:14:31.615333+00:00. The dataset consists of 130 evidence records containing 76 unique values and 53 documented correlations. The observations cover DNS infrastructure details, mail exchangers, nameservers, and subdomains identified via certificate transparency logs. Based strictly on the supplied evidence, this summary outlines infrastructural configurations, patterns, potential security considerations, data limitations, and authorized follow-up actions.

---

### 2. Key Observations
* **Target Domain:** `owasp.org`
* **Infrastructure IP Addresses:**
  * `216.150.1.129`
  * `216.150.16.129`
* **Nameservers:**
  * `fay.ns.cloudflare.com`
  * `west.ns.cloudflare.com`
* **Google Mail Exchangers:**
  * `1 aspmx.l.google.com.`
  * `5 alt1.aspmx.l.google.com.`
  * `5 alt2.aspmx.l.google.com.`
  * `10 alt3.aspmx.l.google.com.`
  * `10 alt4.aspmx.l.google.com.`
* **Subdomains (Observed via Certificate Transparency logs):**
  A wide variety of subdomains were identified in the certificate transparency data, including `admin.owasp.org`, `cheatsheetseries.owasp.org`, `cloud.owasp.org`, `dev.owasp.org`, `discourse.owasp.org`, `docs.owasp.org`, `genai.owasp.org`, `llm.owasp.org`, `prodsec.owasp.org`, `secureflag.owasp.org`, `wiki.owasp.org`, and `www.owasp.org`, among others.

---

### 3. Identified Patterns
* **Data Overlap and Category Linking:** The correlation analysis demonstrates multiple instances where values appear across both DNS and Infrastructure categories (such as the IP addresses `216.150.1.129` and `216.150.16.129`), as well as between Domain and Infrastructure categories (such as nameservers `fay.ns.cloudflare.com` and `west.ns.cloudflare.com`). These shared values represent data relationships within the collected records rather than independent verifications or vulnerabilities.
* **Certificate Transparency Representation:** Every listed subdomain name (`admin.owasp.org`, `dev.owasp.org`, `wiki.owasp.org`, etc.) appears twice within the correlation set, specifically mapped across Certificate Transparency and Subdomain categories. This indicates that these names were discovered through historical or active SSL/TLS certificate issuance records logged publicly.

---

### 4. Potential Security Considerations
* **Subdomain Inventory Management:** The presence of numerous historical and operational subdomains (such as `dev.owasp.org`, `dsandbox.owasp.org`, `haroldtest.owasp.org`, and `tempcali.owasp.org`) suggests that the domain owner maintains a diverse digital footprint. Depending on organizational policies, unmonitored or deprecated subdomains can sometimes remain exposed or improperly decommissioned, which highlights the conditional importance of maintaining an up-to-date internal asset inventory.
* **Email Configuration Consistency:** The presence of prioritized Google mail exchangers (`aspmx.l.google.com`, `alt1` through `alt4`) establishes how mail routing is directed for the domain. Misconfigurations in mail exchanger priorities or associated DNS security records could theoretically impact mail delivery integrity, though the current evidence only reflects the designated routing targets.

---

### 5. Evidence Limitations
* **Point-in-Time Snapshot:** The data represents a static snapshot generated at a specific time (`2026-12-14T05:14:31.615333+00:00`) and may not reflect real-time infrastructure changes.
* **Certificate Transparency Constraints:** Subdomains observed strictly via certificate transparency logs do not confirm that the subdomains are currently active, listening, or hosting accessible web endpoints.
* **Absence of Independent Confirmation:** Correlated categories sharing identical values (e.g., IP addresses or nameservers appearing in multiple record types) do not constitute independent confirmation of operational status or security posture.
* **Incomplete Security Control Data:** While mail exchangers and nameservers are identified, the dataset does not provide exhaustive details on all underlying server applications, specific software versions, or internal network architectures.

---

### 6. Recommended Next Steps
* **Internal Asset Inventory Review:** The authorized domain owner should review internal asset inventories to verify that all discovered subdomains (including `dev.owasp.org`, `dsandbox.owasp.org`, and others) are actively tracked, monitored, and appropriately decommissioned if no longer in use.
* **Access Control Verification:** The authorized domain owner should confirm that administrative endpoints (such as `admin.owasp.org`) and sandbox or testing environments enforce strict authentication and access controls.
* **DNS and Mail Exchange Auditing:** Authorized personnel should periodically audit DNS configurations, nameserver delegations, and mail exchanger priorities to ensure alignment with organizational security policies.
* *Note:* All follow-up actions involving internal asset inventories, access controls, or configuration reviews must be performed exclusively by the authorized domain owner or with explicit authorization. No intrusive testing or exploitation checks should be conducted against third-party assets.

### Human Review Notes

The AI-generated analysis is an analytical aid and must not
be treated as independently verified security findings.

- Google MX records do not independently confirm Google Workspace usage.
- Cloudflare nameservers do not establish website hosting or the hosting
  location of registrar or DNS management portals.
- Certificate-observed subdomains are not confirmed active endpoints.
- SPF and DMARC were assessed; DKIM was not assessed.

All conclusions must be interpreted against the original collected evidence.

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

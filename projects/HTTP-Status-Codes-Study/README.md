# Project 4: HTTP Status Codes in Web Behavior & Security Testing

## 🎯 Objective
To analyze common HTTP status codes across classes and evaluate their role in web application behavior, security testing, and vulnerability identification.

## 🧰 Tools Used
- **Environment:** Research & Web Security Analysis
- **Tools:** HTTP Status Code Specifications (RFC 9110), Markdown

## 📝 Analysis & Findings

### Phase 1: Status Code Classes & Web Application Behavior
Examined core `2xx`, `3xx`, `4xx`, and `5xx` status codes and how they govern normal application routing, caching, and API state handling.
- **Success & Redirection (`200`, `201`, `204`, `301`, `302`, `304`):** `200` confirms normal responses, `201` indicates resource creation, `204` returns an empty body on completion, `301`/`302` direct permanent or temporary navigation via `Location`, and `304` supports conditional caching (`ETag` / `If-Modified-Since`).
- **Client & Server Errors (`400`, `401`, `403`, `404`, `405`, `429`, `500`, `502`, `503`):** `4xx` codes signal client-side issues (malformed input, missing auth, forbidden access, missing resource, disallowed verb, or rate limits), while `5xx` codes indicate server faults, proxy/gateway issues, or service unavailability.

### Phase 2: Security Testing, Vulnerability Identification & Pitfalls
Evaluated how status codes act as differential signals when probing access controls, endpoints, inputs, and rate limits.
- **Differential Vulnerability Signals:** Comparing `401`, `403`, and `200` across roles or HTTP verbs helps spot broken access control; `200`/`301`/`302`/`403` vs. `404` guides content discovery; `500` responses on crafted inputs highlight unhandled error paths; and absence of `429` signals weak throttling.
- **Interpretation Pitfalls:** Soft-404s (`200` with "not found" content), reverse-proxy or WAF overrides (`403`/`429`), and generic error pages require pairing status codes with response body length, headers, and timing checks.

## 📸 Screenshots & Proof of Work

### Common HTTP Status Codes & Security Relevance
| Status Code | Class / Name | Typical Application Role | Security Testing & Vulnerability Signal |
| :--- | :--- | :--- | :--- |
| **200** | `2xx` OK | Standard successful request and response body | Confirms valid resource/endpoint access; check for soft-404s |
| **201 / 204** | `2xx` Created / No Content | Resource created (`201`) or empty success body (`204`) | Validates object creation or state-changing/delete actions |
| **301 / 302** | `3xx` Moved Permanently / Found | Permanent (`301`) or temporary (`302`) redirect | Maps auth gates, route changes, and redirect `Location` targets |
| **304** | `3xx` Not Modified | Reuses fresh cached representation | Shows conditional caching and distinguishes cached vs. live responses |
| **400** | `4xx` Bad Request | Malformed syntax or invalid request structure | Maps parser strictness and input format validation boundaries |
| **401** | `4xx` Unauthorized | Authentication required or missing/invalid | Identifies authentication gates and credential/token checks |
| **403** | `4xx` Forbidden | Authenticated or known identity lacks permission | Key indicator for access-control/IDOR/privilege-bypass testing |
| **404** | `4xx` Not Found | Requested resource or route not found | Baseline missing-resource response during path/endpoint fuzzing |
| **405** | `4xx` Method Not Allowed | HTTP verb not permitted on target resource | Signals active endpoints with restricted methods (`PUT`/`DELETE`/`PATCH`) |
| **429** | `4xx` Too Many Requests | Rate limit exceeded over a time window | Tests brute-force or automated request throttling on sensitive routes |
| **500** | `5xx` Internal Server Error | Unhandled server-side error or exception | Highlights fault paths, potential injection/crash bugs, or error leaks |
| **502 / 503** | `5xx` Bad Gateway / Unavailable | Bad upstream response (`502`) or unavailable/overload (`503`) | Reflects reverse-proxy, upstream health, or load/capacity behavior |

## 💡 Key Takeaways
- HTTP status codes provide fast behavioral clues about routing, authentication, caching, and error handling, but rarely prove a vulnerability by themselves.
- Effective web security testing pairs status code shifts with response body diffs, headers, and timing to avoid false positives from soft-404s or WAF/proxy responses.

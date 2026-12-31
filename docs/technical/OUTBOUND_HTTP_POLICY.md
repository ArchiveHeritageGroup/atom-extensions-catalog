# AHG Extensions for AtoM - Outbound HTTP / SSRF Protection Policy

**Version:** 2.0 (framework 3.0.0, plugins 4.0.0)
**Date:** 2026-12-31
**Author:** The Archive and Heritage Group (Pty) Ltd

---

## 1. Overview

Server-Side Request Forgery (SSRF) attacks trick the server into making HTTP requests to unintended destinations, often internal services or cloud metadata endpoints. AHG Extensions for AtoM uses `HttpClientService` as the safe HTTP client and `XmlParserService` for XXE-protected XML parsing.

From framework 3.0.0 (issue #294) every call made through `HttpClientService` is decided by `OutboundPolicy`: one allow list of outside hosts, internal addresses refused by default, and every call recorded in the `outbound_http_log` table. Section 4 is the operator guide.

---

## 2. HttpClientService

### API

| Method | Description |
|--------|-------------|
| `get($url, $headers, $options)` | Safe GET request |
| `post($url, $body, $headers, $options)` | Safe POST request |
| `request($method, $url, $body, $headers, $options)` | Generic request |
| `isPrivateIp($ip)` | Check if IP is private/reserved |
| `isBlockedHost($host)` | Check against blocked hostnames |

Options (last argument), besides `timeout`, `connectTimeout`, `maxSize`, `verifySsl` and `followRedirects`:

| Option | Meaning |
|--------|---------|
| `caller` | Name written to the call log. Defaults to the calling `Class::method`. |
| `configuredTarget` | `true` when an administrator chose the target in that feature's own configuration (webhooks, OAI-PMH peers, `digitalobject:load` URLs). The allow list is skipped for that host; the internal-address refusal is not. Dropped if a redirect leaves the host. |
| `trustedHost` | One host that may resolve to an internal address. Used by the AI gateway client, because `ai.theahg.co.za` is pinned to 127.0.0.1 on the gateway host. Dropped if a redirect leaves the host. |

A refused call returns `'refused' => true` and an `error` starting `Outbound call refused:`.

### Return Value

All methods return an array:

```php
[
    'status'  => 200,           // HTTP status code (0 on connection failure)
    'body'    => '...',         // Response body
    'headers' => ['Key' => 'Value'],
    'error'   => null,          // Error message, or null on success
]
```

### Usage Example

```php
use AtomFramework\Services\HttpClientService;

// Simple GET
$response = HttpClientService::get('https://api.example.com/data');
if ($response['status'] === 200) {
    $data = json_decode($response['body'], true);
}

// POST with custom headers
$response = HttpClientService::post(
    'https://api.example.com/submit',
    json_encode($payload),
    ['Content-Type' => 'application/json'],
    ['timeout' => 30]
);
```

---

## 3. SSRF Protections

### 3.1 URL Scheme Allowlist
Only `http` and `https` schemes are permitted. File, FTP, gopher, etc. are blocked.

### 3.2 Internal Address Blocking
Every resolved address is checked against an explicit range list in `OutboundPolicy::isInternalIp()`:
- `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` (RFC 1918)
- `127.0.0.0/8` (loopback), `0.0.0.0/8`
- `169.254.0.0/16` (link-local)
- `100.64.0.0/10` (carrier-grade NAT)
- `224.0.0.0/4` (multicast), `240.0.0.0/4` and the documentation and benchmarking ranges (reserved)
- IPv6: `::1`, `::`, `fc00::/7` (unique local), `fe80::/10` (link-local), `ff00::/8` (multicast), documentation and translation ranges
- IPv4-mapped IPv6 (`::ffff:127.0.0.1`) is judged by the IPv4 address inside it

If any one of a host's addresses is internal, the call is refused.

### 3.3 Cloud Metadata Blocking
Hardcoded blocked hosts:
- `169.254.169.254` (AWS/GCP/Azure metadata), `fd00:ec2::254`, `100.100.100.200`
- `metadata.google.internal`, `metadata.internal`, `metadata`

Metadata addresses are refused even for a host on the internal list.

### 3.4 DNS Pre-Resolution
Before connecting, the hostname is resolved (A records, or AAAA records when there are none) and all addresses are checked. A host that does not resolve is refused. This prevents DNS rebinding attacks where a hostname initially resolves to a public IP, then changes to a private IP.

### 3.5 Redirect IP Re-Validation
Redirects are followed manually (not via `CURLOPT_FOLLOWLOCATION`). Each redirect target is subjected to the full SSRF check (scheme, DNS, IP validation).

### 3.6 Connection Pinning
The first resolved IP is pinned via `CURLOPT_RESOLVE` to prevent DNS changes between resolution and connection.

---

## 4. Allow List and Call Log (operators)

### 4.1 What is checked

| Check | Default | Change it with |
|-------|---------|----------------|
| Internal and metadata addresses | Refused | `outbound_internal_hosts` lets named hosts resolve internally (never to a metadata address) |
| Host on the allow list | Built-in list plus `outbound_allowed_hosts` | `outbound_allowed_hosts` |
| Hosts not on the list | Let through and logged as `unlisted` (monitor mode) | `outbound_policy_mode` = `enforce` refuses them |

: Outbound policy checks

The built-in list covers the services the extensions call: the AHG AI gateway (`ai.theahg.co.za`); Wikidata (`www.wikidata.org`, `query.wikidata.org`), VIAF, Library of Congress (`id.loc.gov`), ISNI, Getty (`vocab.getty.edu`) and GeoNames (`secure.geonames.org`, `api.geonames.org`); DataCite (`api.datacite.org`, `api.test.datacite.org`), `doi.org` and Crossref; Open Library and Google Books; Microsoft Graph (`graph.microsoft.com`, `login.microsoftonline.com`, `*.sharepoint.com`).

Webhooks, OAI-PMH harvest and peer search, and `digitalobject:load` URLs are allowed by their own configuration, so they need no allow-list entry. They are still refused if they point at an internal address. A webhook whose URL is not HTTPS or resolves to an internal address cannot be saved.

### 4.2 Settings

All three are rows in `ahg_settings` (group `outbound`). Host lists take one host per line or comma separated; `*.example.org` matches every subdomain of example.org but not example.org itself.

| Setting | Values |
|---------|--------|
| `outbound_policy_mode` | `monitor` (default) or `enforce` |
| `outbound_allowed_hosts` | Extra hosts, added to the built-in list |
| `outbound_internal_hosts` | Hosts that may resolve to an internal address, for example a local Fuseki or LibreTranslate |
| `outbound_log_retention_days` | Days to keep log rows (default 90) |

: Outbound policy settings

### 4.3 Command line

```bash
php bin/atom outbound:policy                          # mode, allow list, last 24 hours
php bin/atom outbound:policy --add=api.example.org    # or --add=*.example.org
php bin/atom outbound:policy --remove=api.example.org
php bin/atom outbound:policy --allow-internal=fuseki.example.local
php bin/atom outbound:policy --deny-internal=fuseki.example.local
php bin/atom outbound:policy --unlisted               # hosts let through in monitor mode
php bin/atom outbound:policy --log=50 --refused       # latest refused calls
php bin/atom outbound:policy --mode=enforce
```

### 4.4 Moving to enforce mode

1. Run in monitor mode for a week or two of normal use.
2. `php bin/atom outbound:policy --unlisted` lists every host called that is not on the list.
3. Add the ones that are legitimate with `--add`.
4. Switch with `--mode=enforce`, then watch `--log=50 --refused` for a few days.

### 4.5 The call log

Table `outbound_http_log` holds one row per call and per redirect hop: time, caller (`Class::method`), method, scheme, host, port, path, resolved address, decision (`allowed`, `unlisted` or `refused`), reason, HTTP status, transport error and duration. The query string is never stored, because some services take keys in it (GeoNames user names, for example). Rows older than `outbound_log_retention_days` are pruned as calls are made.

The table comes with the framework install. Existing sites add it with `atom-framework/database/migrations/2026_12_31_outbound_http_log.sql`.

### 4.6 Not yet covered

Calls that do not go through `HttpClientService` are neither checked nor logged. Most remaining direct cURL calls in the plugins reach local services (Elasticsearch, Fuseki, Ollama through the gateway host); the outside ones still to move are listed in section 9.

---

## 5. XmlParserService - XXE Protection

### API

| Method | Description |
|--------|-------------|
| `parseString($xml)` | SimpleXML with `LIBXML_NONET | LIBXML_NOCDATA` |
| `parseFile($filepath)` | SimpleXML from file |
| `loadDom($xml)` | DOMDocument with XXE protection |
| `loadDomFile($filepath)` | DOMDocument from file |

### Usage

```php
use AtomFramework\Services\XmlParserService;

// Parse XML string
$xml = XmlParserService::parseString($xmlContent);

// Parse XML file (e.g., EAD import)
$xml = XmlParserService::parseFile('/path/to/finding-aid.xml');

// Load as DOMDocument
$dom = XmlParserService::loadDom($xmlContent);
```

### Flags
- `LIBXML_NONET` - Disables network access during parsing
- `LIBXML_NOCDATA` - Merges CDATA sections into text nodes
- `substituteEntities = false` - Prevents entity expansion on DOMDocument

---

## 6. SSL/TLS Policy

- SSL verification is ON by default (`CURLOPT_SSL_VERIFYPEER = true`)
- To override (development only): pass `'verifySsl' => false` in options
- The system CA bundle is used (OS-managed)

---

## 7. Defaults

| Setting | Value |
|---------|-------|
| Timeout | 15 seconds |
| Connect timeout | 10 seconds |
| Max response size | 10 MB |
| Max redirects | 5 |
| SSL verification | ON |
| User agent | `AtoM-Heratio/2.8 (Archive Management System)` |

---

## 8. Fixed Vulnerabilities (Issue #197)

### 8.1 LibraryCoverService - SSL Disabled (HIGH)
- **File:** `atom-framework/src/Services/LibraryCoverService.php`
- **Problem:** `CURLOPT_SSL_VERIFYPEER => false` on all outbound requests
- **Fix:** Migrated to `HttpClientService::get()` (SSL on by default, SSRF protection)

### 8.2 IsbnLookupService - No SSRF Protection (MEDIUM)
- **File:** `atom-framework/src/Services/IsbnLookupService.php`
- **Problem:** Direct curl with no private IP checking
- **Fix:** Migrated `httpGet()` to use `HttpClientService::get()`

---

## 9. Migration Guide for Locked Plugins

Locked plugins with outbound HTTP that should be migrated in future releases:

| Plugin | File(s) | Priority | Notes |
|--------|---------|----------|-------|
| ahgIiifPlugin | IIIF manifest fetching | Medium | Fetches external IIIF resources |
| ahgMuseumPlugin | Getty and Wikidata/VIAF linkage | Low | Read-only public APIs |
| ahgLibraryPlugin | Crossref, WorldCat, SUSHI, Z39.50, covers | Medium | Some targets are user-configured |
| ahgResearchPlugin | ORCID | Low | External API with auth |
| ahgSecurityClearancePlugin | OIDC discovery and token | Medium | Configured identity provider |
| ahgRegistryPlugin | OAuth | Medium | External API with auth |
| ahgPortableExportPlugin | Zenodo deposit | Low | External API with auth |
| ahgSemanticSearchPlugin | WordNet sync | Low | Wikidata and VIAF moved in 4.0.0 |
| ahgFederationPlugin | Federated search (parallel cURL) | High | OAI-PMH harvest and peer search moved in 4.0.0 |

: Plugins with outbound calls still to move

Moved in 4.0.0 (#294): ahgAPIPlugin webhooks, ahgDoiPlugin (DataCite, doi.org), ahgAuthorityPlugin (Wikidata, VIAF, ULAN, LCNAF, ISNI), ahgAuthorityResolutionPlugin (Wikidata, VIAF, GeoNames), ahgFederationPlugin OAI-PMH harvest and peer search, ahgSemanticSearchPlugin Wikidata and VIAF.

### Migration Steps

1. Replace direct `curl_init()` / `curl_exec()` with `HttpClientService::get()` or `::post()`
2. Remove explicit `CURLOPT_SSL_VERIFYPEER => false`
3. Remove manual redirect following (HttpClientService handles it)
4. Handle the return array format: `$response['status']`, `$response['body']`, `$response['error']`

---

## 10. Audit Checklist

- [ ] All outbound HTTP uses `HttpClientService` (no direct `curl_init`)
- [ ] No `CURLOPT_SSL_VERIFYPEER => false` in production code
- [ ] User-provided URLs are never fetched without SSRF protection
- [ ] XML parsing uses `XmlParserService` (no direct `simplexml_load_string`)
- [ ] Response data is validated before use (JSON decoded, size checked)

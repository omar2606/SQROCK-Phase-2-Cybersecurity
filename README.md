# SQROCK Cybersecurity Internship, Phase 2 (Days 16-30)

Phase 2 of my SQROCK internship moves from social engineering to web, network and infrastructure security. Each day is a Python tool that either finds a weakness or defends against one. The work ends with an automated scanner (Day 30) that runs the earlier tools and writes a single security report.

Phase 1 (Days 1-15) is in [SQROCK-Cybersecurity-Internship](https://github.com/omar2606/SQROCK-Cybersecurity-Internship).

> Everything runs against local test servers, containers or sample data.

## What's inside

| Day | Folder | What it does |
| --- | --- | --- |
| 16 | [HTTP Security Headers](Day16-HTTP-Security-Header-Analysis) | Checks a site for missing headers (CSP, HSTS, X-Frame-Options and others) |
| 17 | [Port Scanning](Day17-Local-Network-Port-Scanning) | TCP connect scanner for a local host |
| 18 | [SQLi Log Detector](Day18-SQLi-Log-Detector) | Detects SQL injection patterns in web server logs, including URL-encoded payloads |
| 19 | [Docker Misconfiguration](Day19-Docker-Misconfiguration-Scanner) | Audits a Dockerfile for risky settings (running as root, `latest` tags, exposed SSH port) |
| 20 | [Directory Brute Force](Day20%20Web%20Directory%20Brute-Force%20Simulation) | Wordlist-based directory discovery against a test server, plus a remediation brief |
| 21 | [XSS Sanitizer](Day21%20XSS%20Payload%20Sanitizer) | Escapes and neutralises XSS payloads |
| 22 | [API Rate Limiting](Day22%20API%20Rate%20Limiting%20Token%20Bucket%20Logic) | Token bucket rate limiter tested with bursts of requests |
| 23 | [PostgreSQL Credential Audit](Day23%20PostgreSQL%20Database%20Credential%20Auditing) | Checks database accounts against weak and default passwords |
| 24 | [Threat Intel IP Blocking](Day24%20Automated%20Threat%20Intel%20IP%20Blocking%20Pipeline) | Takes threat intel indicators and generates block rules |
| 25 | [Magic Bytes Validator](Day25%20File%20Upload%20Vulnerability%20%26%20Magic%20Bytes%20Validator) | Validates uploads by file signature, not extension |
| 26 | [Custom WAF](Day26%20Custom%20WAF) | Small web application firewall built from the Day 18 and Day 21 detectors |
| 27 | [Vulnerability Report Aggregator](Day27%20Automated%20Vulnerability%20Report%20Aggregator) | Merges Bandit and Trivy JSON output into one normalised report |
| 28 | [SIEM Alert Webhook](Day28%20SIEM%20Alert%20Trigger%20Automation) | Formats SIEM alerts and sends them to a chat webhook |
| 29 | [Incident Containment](Day29%20Incident%20Containment%20%26%20Asset%20Isolation) | Automates isolation steps for a compromised host and logs each action |
| 30 | [Automated Scanner](Day%2030) | Runs the Phase 2 tools in sequence and writes `final_security_report.txt` |

## Skills covered

Web application security (OWASP Top 10 basics), log-based detection, WAF rules, container security, threat intel automation, SIEM alerting, containment and reporting.

## Running

Python 3.10 or newer.

```bash
pip install requests
cd "Day18-SQLi-Log-Detector"
python sqli_log_detection_engine.py
```

Day 30 runs the other days' scripts as subprocesses:

```bash
cd "Day 30"
python main_scanner.py
```

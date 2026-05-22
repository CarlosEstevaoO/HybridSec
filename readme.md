# HybridSec Scanner
# https://www.instagram.com/hybridsec
# https://discord.gg/SEfnjxf3BW

Educational Web Security Scanner written in Python.

A modular web reconnaissance and security auditing tool focused on:
- security headers
- TLS analysis
- WAF detection
- WordPress enumeration
- endpoint discovery
- exposed files
- upload panels
- risk scoring
- HTML/JSON reports

---

# Features

- Security Headers Analysis
- Advanced Security Headers Detection
- TLS/SSL Inspection
- WAF Detection
- Open Ports Scan
- robots.txt & sitemap.xml Analysis
- WordPress Detection
- Plugin Enumeration
- Upload Endpoint Discovery
- Admin Panel Discovery
- Sensitive Files Detection
- Backup Files Detection
- JavaScript Endpoint Extraction
- GraphQL Detection
- Swagger/OpenAPI Detection
- Parameter Discovery
- Subdomain Enumeration
- REST API Detection
- HTML & JSON Reports
- Risk Scoring System
- Logging System

---

# Installation

## Clone repository

```bash
git clone https://github.com/SEUUSUARIO/HybridSec.git
cd HybridSec
```

## Create virtual environment

```bash
python3 -m venv venv
```

## Activate virtual environment

### Linux

```bash
source venv/bin/activate
```

### Windows

```powershell
venv\Scripts\activate
```

## Install dependencies

```bash
pip install -r requirements.txt
```

---

# Usage

```bash
python main.py
```

Then enter the target URL:

```txt
https://example.com
```

---

# Project Structure

```txt
HybridSec/
├── core/
├── wordlists/
├── logs/
├── reports/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Reports

The scanner automatically generates:
- JSON reports
- HTML reports
- log files

Saved inside:
- `/reports`
- `/logs`

---

# Disclaimer

This project is intended for educational and authorized security testing purposes only.

The author is not responsible for misuse or illegal activities.

---

# License

MIT License
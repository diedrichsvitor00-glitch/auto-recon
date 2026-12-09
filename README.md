# Auto-Recon

Automated reconnaissance tool in Python for learning and authorised security assessments.

It discovers subdomains, checks which ones have live web servers, scans common ports, and saves everything as a JSON report.

## What it does

1. **Subdomain discovery** (`modules/subdomains.py`)
   Queries the public crt.sh certificate transparency API and validates the results with DNS resolution, keeping only subdomains that resolve to an IP.
2. **HTTP probing** (`modules/http_probe.py`)
   Tests HTTPS first, then HTTP, for each live subdomain and records the status code.
3. **Port scanning** (`modules/port_scanner.py`)
   Scans the unique IPs for common TCP ports: 21, 22, 23, 80, 443, 8080 and 8443.
4. **Report**
   Saves the combined result as JSON in `output/`.

## Project structure

```text
auto-recon/
├── recon.py            # Entry point (CLI)
├── modules/
│   ├── __init__.py
│   ├── subdomains.py
│   ├── http_probe.py
│   └── port_scanner.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10+
- `requests` and `urllib3` (see `requirements.txt`)

## Installation

```bash
git clone https://github.com/<your-username>/auto-recon.git
cd auto-recon
pip install -r requirements.txt
```

## Usage

```bash
python recon.py -d example.com
python recon.py -d example.com -o relatorio.json
```

The report is saved to `output/<domain>.json` by default.

## Example output

```json
[
    {
        "subdominio": "www.example.com",
        "ip": "93.184.216.34",
        "web": [
            {
                "url": "https://www.example.com",
                "status": 200
            }
        ],
        "portas_abertas": [80, 443]
    }
]
```

The values above are illustrative only.

## Legal notice

Use this tool only on domains you own or have explicit written authorisation to test. Unauthorised scanning may be illegal. The author is not responsible for misuse.

## Author

Vítor Cipili Diedrichs — Junior SOC Analyst candidate, learning cybersecurity through TryHackMe and hands-on Python projects.

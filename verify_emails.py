"""
Check likely founder email addresses WITHOUT sending any email.

For each founder it:
  1. builds the common address patterns (first@, first.last@, flast@, firstl@)
  2. looks up the domain's MX (mail server) records
  3. optionally asks the mail server if it would accept each address (SMTP RCPT TO)
  4. tests a random fake address to spot "catch-all" domains that accept everything

Usage:
  pip install dnspython
  python verify_emails.py founders_sample.csv --mx-only      (safe default: DNS only)
  python verify_emails.py founders_sample.csv                (adds the SMTP check)

Notes:
  - Many home networks and cloud hosts block port 25, so the SMTP step may show "unknown".
  - Microsoft 365 and some providers accept everything, so results there are weak.
  - Keep the delay between checks so you do not hammer anyone's mail server.
"""
import argparse
import csv
import random
import smtplib
import socket
import string
import time

try:
    import dns.resolver
except ImportError:
    raise SystemExit("Please install dnspython first:  pip install dnspython")


def patterns(name, domain):
    """Common address patterns for a founder's name."""
    parts = name.lower().replace(".", "").split()
    first, last = parts[0], parts[-1]
    return [f"{first}@{domain}", f"{first}.{last}@{domain}",
            f"{first[0]}{last}@{domain}", f"{first}{last[0]}@{domain}"]


def find_mx(domain):
    """Return the main mail server for a domain, or None if it has none."""
    try:
        answers = dns.resolver.resolve(domain, "MX")
        best = sorted(answers, key=lambda r: r.preference)[0]
        return str(best.exchange).rstrip(".")
    except Exception:
        return None


def smtp_code(host, address, sender):
    """Ask the server about one address. No message is ever sent. Returns the reply code or None."""
    try:
        with smtplib.SMTP(host, 25, timeout=12) as server:
            server.helo(socket.getfqdn())
            server.mail(sender)
            code, _ = server.rcpt(address)
            return code
    except Exception:
        return None


def label(code, catch_all):
    """Turn a reply code into a simple label."""
    if code is None:
        return "unknown"
    if catch_all:
        return "risky (catch-all)"
    if code == 250:
        return "valid"
    if 500 <= code < 600:
        return "invalid"
    return "unknown"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_file", help="CSV with columns: founder,company,domain")
    parser.add_argument("--mx-only", action="store_true", help="only check DNS, never connect to mail servers")
    parser.add_argument("--sender", default="check@example.com", help="sender address used in the SMTP check")
    parser.add_argument("--delay", type=float, default=3.0, help="seconds to wait between checks")
    parser.add_argument("--out", default="results.csv")
    args = parser.parse_args()

    rows = []
    with open(args.csv_file, newline="", encoding="utf-8") as f:
        for person in csv.DictReader(f):
            host = find_mx(person["domain"])
            if not host:
                rows.append([person["founder"], person["company"], person["domain"], "no MX", "", "", "", "invalid domain"])
                continue
            if args.mx_only:
                for address in patterns(person["founder"], person["domain"]):
                    rows.append([person["founder"], person["company"], person["domain"], host, "not checked", address, "", "MX ok, mailbox not checked"])
                continue

            fake = "".join(random.choices(string.ascii_lowercase, k=14)) + "@" + person["domain"]
            catch_all = smtp_code(host, fake, args.sender) == 250
            for address in patterns(person["founder"], person["domain"]):
                code = smtp_code(host, address, args.sender)
                rows.append([person["founder"], person["company"], person["domain"], host, catch_all, address, code, label(code, catch_all)])
                time.sleep(args.delay)

    with open(args.out, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["founder", "company", "domain", "mx_host", "catch_all", "address_tested", "smtp_code", "result"])
        writer.writerows(rows)
    print(f"Done. {len(rows)} rows written to {args.out}")


if __name__ == "__main__":
    main()

"""Extract domain observations from the headers and plain-text body of an email."""

import argparse
import json
import re
from email import policy
from email.parser import BytesParser
from ipaddress import ip_address
from pathlib import Path
from urllib.parse import urlsplit


URL_PATTERN = re.compile(r'''\b(?:https?|hxxps?)://[^\s<>"']+''', re.IGNORECASE)


def add_domain(observations: dict[str, list[str]], hostname: str, source: str) -> None:
    """Record a domain and the email field where it appeared."""
    domain = hostname.lower().rstrip(".")
    if "." not in domain:
        return
    try:
        ip_address(domain)
    except ValueError:
        sources = observations.setdefault(domain, [])
        if source not in sources:
            sources.append(source)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("email_file", type=Path, help="Path to a saved .eml file")
    args = parser.parse_args()

    try:
        with args.email_file.open("rb") as email_file:
            message = BytesParser(policy=policy.default).parse(email_file)
    except OSError as error:
        parser.error(f"Could not read {args.email_file}: {error.strerror}")

    observations: dict[str, list[str]] = {}
    for header_name, source in (("From", "from"), ("Reply-To", "reply_to")):
        for header in message.get_all(header_name, []):
            for address in header.addresses:
                add_domain(observations, address.domain, source)

    body = message.get_body(preferencelist=("plain",))
    if body is not None:
        for match in URL_PATTERN.finditer(body.get_content(errors="replace")):
            url = match.group().replace("[.]", ".").rstrip(".,;!?)")
            try:
                hostname = urlsplit(url).hostname
            except ValueError:
                continue
            if hostname:
                add_domain(observations, hostname, "body_url")

    for domain, sources in observations.items():
        print(json.dumps({
            "event_type": "phishing_ioc_observation",
            "ioc_domain": domain,
            "source_fields": sources,
        }, separators=(",", ":")))


if __name__ == "__main__":
    main()

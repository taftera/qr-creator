#!/usr/bin/env python3
"""Generate a QR code image from a URL, saved under a filename derived from its domain."""

import argparse
import sys
from pathlib import Path
from urllib.parse import urlparse

import qrcode


def domain_to_filename(url: str) -> str:
    parsed = urlparse(url if "://" in url else f"//{url}")
    domain = parsed.netloc or parsed.path.split("/")[0]
    if not domain:
        raise ValueError(f"Could not extract a domain from URL: {url}")
    return domain.replace(".", "-")


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a QR code PNG from a URL.")
    parser.add_argument("url", help="The URL to encode, e.g. https://www.example.com")
    parser.add_argument(
        "-o", "--output-dir", default="qr-codes", help="Directory to save the QR code in (default: qr-codes)"
    )
    args = parser.parse_args()

    try:
        filename = domain_to_filename(args.url)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{filename}.png"

    img = qrcode.make(args.url)
    img.save(output_path)
    print(f"Saved QR code to {output_path}")


if __name__ == "__main__":
    main()

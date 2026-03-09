#!/usr/bin/env python3
"""CLI utility that generates random proxy endpoints."""

from __future__ import annotations

import argparse
import random
from pathlib import Path

PRIVATE_FIRST_OCTETS = {0, 10, 127, 169, 172, 192, 198}


def random_public_ipv4() -> str:
    """Return a pseudo-random public-looking IPv4 address."""
    while True:
        first = random.randint(1, 223)
        if first in PRIVATE_FIRST_OCTETS:
            continue

        second = random.randint(0, 255)
        if first == 100 and 64 <= second <= 127:
            continue
        if first == 172 and 16 <= second <= 31:
            continue
        if first == 192 and second == 168:
            continue
        if first == 198 and second in {18, 19, 51}:
            continue

        third = random.randint(0, 255)
        fourth = random.randint(1, 254)
        return f"{first}.{second}.{third}.{fourth}"


def generate_proxy(protocol: str) -> str:
    """Build one proxy endpoint in protocol://ip:port format."""
    port = random.randint(1024, 65535)
    return f"{protocol}://{random_public_ipv4()}:{port}"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate random proxy endpoints for testing/demo use."
    )
    parser.add_argument("-n", "--count", type=int, default=10, help="Number of proxies")
    parser.add_argument(
        "-p",
        "--protocol",
        choices=["http", "https", "socks4", "socks5"],
        default="http",
        help="Proxy protocol",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Optional file path to save generated proxies",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.count < 1:
        raise ValueError("count must be >= 1")

    proxies = [generate_proxy(args.protocol) for _ in range(args.count)]
    result = "\n".join(proxies)

    if args.output:
        args.output.write_text(result + "\n", encoding="utf-8")
        print(f"Saved {args.count} proxies to {args.output}")
    else:
        print(result)


if __name__ == "__main__":
    main()

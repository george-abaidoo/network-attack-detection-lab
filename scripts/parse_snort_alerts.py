#!/usr/bin/env python3
"""
parse_snort_alerts.py - summarise a Snort 'fast' alert file for a shift report.

Snort's -A fast format writes one line per alert, e.g.:

  01/05-14:32:07.123456  [**] [1:1000006:1] LAB Exploit - vsftpd 2.3.4 backdoor
  trigger [**] [Priority: 0] {TCP} 192.168.56.101:40112 -> 192.168.56.102:21

This script counts alerts by signature and by source IP, and flags the busiest
talkers, so a Tier 1 analyst can see at a glance what happened over a shift.

Usage:
    python3 parse_snort_alerts.py /path/to/alert
    python3 parse_snort_alerts.py /path/to/alert --top 5
"""

import argparse
import re
from collections import Counter

# Pull SID, message, source IP and destination IP out of one alert line.
LINE_RE = re.compile(
    r"\[\d+:(?P<sid>\d+):\d+\]\s+(?P<msg>.*?)\s+\[\*\*\]"
    r".*?\{(?P<proto>\w+)\}\s+(?P<src>[\d.]+)(?::\d+)?\s+->\s+(?P<dst>[\d.]+)"
)


def parse(path):
    sigs, sources, pairs = Counter(), Counter(), Counter()
    total, unparsed = 0, 0
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if "[**]" not in line:
                continue
            total += 1
            m = LINE_RE.search(line)
            if not m:
                unparsed += 1
                continue
            sigs[f"[{m['sid']}] {m['msg']}"] += 1
            sources[m["src"]] += 1
            pairs[f"{m['src']} -> {m['dst']}"] += 1
    return total, unparsed, sigs, sources, pairs


def show(title, counter, top):
    print(f"\n{title}")
    print("-" * len(title))
    if not counter:
        print("  (none)")
        return
    for name, count in counter.most_common(top):
        print(f"  {count:>5}  {name}")


def main():
    ap = argparse.ArgumentParser(description="Summarise a Snort fast alert file.")
    ap.add_argument("alertfile", help="path to the Snort 'alert' file")
    ap.add_argument("--top", type=int, default=10, help="rows per section (default 10)")
    args = ap.parse_args()

    total, unparsed, sigs, sources, pairs = parse(args.alertfile)

    print("=" * 52)
    print(" SNORT ALERT SUMMARY")
    print("=" * 52)
    print(f"Total alerts:        {total}")
    print(f"Unique signatures:   {len(sigs)}")
    print(f"Unique source IPs:   {len(sources)}")
    if unparsed:
        print(f"Lines not parsed:    {unparsed}")

    show("TOP SIGNATURES", sigs, args.top)
    show("TOP SOURCE IPs", sources, args.top)
    show("TOP SOURCE -> DEST PAIRS", pairs, args.top)
    print()


if __name__ == "__main__":
    main()

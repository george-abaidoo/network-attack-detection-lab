# Network Attack Detection Lab

A hands-on detection lab: an isolated environment where reconnaissance, brute-force and exploitation attacks are caught with **custom Snort IDS rules** and **Wireshark**, then triaged the way a Tier 1 SOC analyst would.

> I originally built the attacker side of this lab to teach Nmap and Metasploit practicals at Academic City University. This project adds the defender's side: a network sensor that watches the traffic, a set of custom detection rules I wrote, packet-level verification, and a written triage report format for each alert.

---

## Lab architecture

```mermaid
flowchart LR
    subgraph HON["VirtualBox host-only network 192.168.56.0/24 (no internet)"]
        K["Kali Linux<br/>Attacker<br/>192.168.56.101"]
        M["Metasploitable 2<br/>Vulnerable target<br/>192.168.56.102"]
        S["Ubuntu Server<br/>Snort IDS sensor<br/>192.168.56.103<br/>(promiscuous mode)"]
    end
    K -- "Nmap, Hydra, msfconsole" --> M
    S -. "sniffs all traffic" .-> K
    S -. "sniffs all traffic" .-> M
```

*The IP addresses are examples. Check your own with `ip a`.*

## What this lab does

1. Generates realistic attack traffic against a deliberately vulnerable host.
2. Detects each attack with custom Snort rules ([`rules/local.rules`](rules/local.rules)).
3. Confirms every alert at packet level in Wireshark (true or false positive?).
4. Produces a Tier 1 triage report for each alert, with severity and escalation decision ([`reports/`](reports/)).
5. Summarises alert volume with a Python parser ([`scripts/parse_snort_alerts.py`](scripts/parse_snort_alerts.py)).

## Attacks and their detections

| # | Attack | MITRE ATT&CK | Detection (SID) |
|---|---|---|---|
| 1 | ICMP ping sweep (`nmap -sn`) | T1018 Remote System Discovery | 1000001 |
| 2 | TCP SYN port scan (`nmap -sS`) | T1046 Network Service Discovery | 1000002 |
| 3 | XMAS and NULL scans | T1046 Network Service Discovery | 1000003, 1000004 |
| 4 | FTP password brute force (Hydra) | T1110.001 Password Guessing | 1000005 |
| 5 | vsftpd 2.3.4 backdoor (Metasploit) | T1190 Exploit Public-Facing Application | 1000006, 1000007 |
| 6 | Samba `usermap_script` (Metasploit) | T1190 Exploit Public-Facing Application | 1000008 |
| 7 | Ingreslock backdoor shell (port 1524) | T1059.004 Unix Shell | 1000009 |
| 8 | Root shell activity after exploitation | T1059.004 Unix Shell | 1000010 |

## Repository structure

```
├── docs/
│   ├── 01-lab-setup.md          # building the VMs, network and Snort sensor
│   ├── 02-run-attacks-with-snort.md  # running the sensor against each attack
│   └── 03-wireshark-analysis.md # display filters and how to verify each alert
├── rules/local.rules            # custom Snort detection rules
├── reports/                     # Tier 1 triage report format + a worked example
├── scripts/parse_snort_alerts.py
└── teaching/student-worksheet.md
```

## Skills demonstrated

- Writing and tuning IDS signatures (Snort rule syntax, thresholds, flow options)
- Packet analysis and alert validation in Wireshark
- Mapping attacker behaviour to MITRE ATT&CK
- Alert triage, severity assessment and escalation write-ups
- Python for log parsing and reporting
- Building isolated, safe security lab environments

## ⚠️ Ethics and safety

Everything here runs on an isolated **host-only** network with no route to the internet. Metasploitable 2 is intentionally vulnerable and must never be connected to a real network. Only scan and attack systems you own or have written permission to test.

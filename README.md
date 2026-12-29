# Network Attack Detection Lab

Detecting reconnaissance, brute-force and exploitation attacks in an isolated lab with **Snort IDS** and **Wireshark**, and triaging the alerts as a Tier 1 SOC analyst would.

> I first built this lab to teach Nmap and Metasploit practicals at Academic City University. This project adds the defender's side: a network sensor that watches every attack, custom detection rules, packet-level evidence, and a written triage report for each alert.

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

## Objectives

1. Generate realistic attack traffic against a deliberately vulnerable host.
2. Detect each attack with custom Snort rules ([`rules/local.rules`](rules/local.rules)).
3. Confirm every alert at packet level in Wireshark (true or false positive?).
4. Write a Tier 1 triage report for each alert, with severity and escalation decision ([`reports/`](reports/)).
5. Summarise alert volume with a Python parser ([`scripts/parse_snort_alerts.py`](scripts/parse_snort_alerts.py)).

## Attack scenarios and detections

| # | Attack | MITRE ATT&CK | Detection (SID) | Status |
|---|---|---|---|---|
| 1 | ICMP ping sweep (`nmap -sn`) | T1018 Remote System Discovery | 1000001 | ⬜ |
| 2 | TCP SYN port scan (`nmap -sS`) | T1046 Network Service Discovery | 1000002 | ⬜ |
| 3 | XMAS and NULL scans | T1046 Network Service Discovery | 1000003, 1000004 | ⬜ |
| 4 | FTP password brute force (Hydra) | T1110.001 Password Guessing | 1000005 | ⬜ |
| 5 | vsftpd 2.3.4 backdoor (Metasploit) | T1190 Exploit Public-Facing Application | 1000006, 1000007 | ⬜ |
| 6 | Samba `usermap_script` (Metasploit) | T1190 Exploit Public-Facing Application | 1000008 | ⬜ |
| 7 | Ingreslock backdoor shell (port 1524) | T1059.004 Unix Shell | 1000009 | ⬜ |
| 8 | Root shell activity after exploitation | T1059.004 Unix Shell | 1000010 | ⬜ |

*Replace ⬜ with ✅ once you have run the attack, captured the alert and written the report.*

## Results

<!-- Fill in after running the lab, e.g.:
- 8 of 8 attack scenarios detected; 2 rules tuned to cut false positives (see reports/).
- Total alerts: ___ | True positives: ___ | False positives: ___
- Key screenshot: -->

*To be completed after the lab runs. Screenshots go in [`screenshots/`](screenshots/).*

## Repository structure

```
├── docs/
│   ├── 01-lab-setup.md          # building the VMs, network and Snort sensor
│   ├── 02-attack-scenarios.md   # exact commands for each attack
│   └── 03-wireshark-analysis.md # display filters and how to verify each alert
├── rules/local.rules            # custom Snort detection rules
├── reports/                     # Tier 1 triage reports, one per alert
├── scripts/parse_snort_alerts.py
├── captures/                    # small .pcap files of each attack
├── screenshots/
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

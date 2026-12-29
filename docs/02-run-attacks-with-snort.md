# 02 – Running the Attacks While Snort Watches

This project is the **defender's half** of a lab you already have. The attack
commands live in your own ethical-hacking lab guide (the Metasploitable 2 guide
you use with students). This document does not repeat them. It tells you how to
run the sensor so that each attack in that guide produces an alert you can
analyse.

## The workflow for every scenario

1. **Start the sensor** on the Ubuntu VM (see [01-lab-setup.md](01-lab-setup.md)):
   ```bash
   sudo snort -A console -q -c /etc/snort/snort.conf -i enp0s3
   ```
2. **Start a packet capture** in a second terminal, named for the scenario:
   ```bash
   sudo tcpdump -i enp0s3 -w ~/captures/scenario-02-syn-scan.pcap
   ```
3. **Run one exercise** from your attack guide on the Kali VM.
4. **Watch the alert** appear in the Snort console. Note the SID.
5. **Stop the capture** (`Ctrl+C`) and open the `.pcap` in Wireshark
   ([03-wireshark-analysis.md](03-wireshark-analysis.md)).
6. **Write the triage report** for that alert ([../reports/TEMPLATE.md](../reports/TEMPLATE.md)).

## Which rule catches which exercise

Mapping your attack guide to the rules in [`rules/local.rules`](../rules/local.rules):

| Your attack guide exercise | Snort rule SID | Alert message |
|---|---|---|
| 1 – Host discovery (`nmap -sn`) | 1000001 | ICMP ping sweep |
| 1 – Port scan (`nmap -sS`) | 1000002 | TCP SYN port scan |
| 2 – XMAS / NULL scans | 1000003 / 1000004 | XMAS scan / NULL scan |
| 3 – vsftpd 2.3.4 backdoor | 1000006, 1000007 | backdoor trigger, port 6200 access |
| 4 – Samba usermap_script | 1000008 | Samba username map script attempt |
| 6 – Java RMI | 1000009 | Java RMI registry access |
| 7 – Hydra SSH brute force | 1000005 | SSH login attempts |
| 8 – DVWA SQLi / XSS / cmd injection | 1000010 / 1000011 / 1000012 | web attack alerts |

> **Exercise 5 (distcc)** has no custom rule yet. Leaving one gap is deliberate:
> running an attack that your sensor *doesn't* catch is itself a finding. Note in
> your report that the exploit succeeded with no alert, and that this is the kind
> of blind spot a SOC closes by adding detection. Writing a rule for it is a good
> exercise once the others work.

## A note on the detection rules

These rules are written for a quiet, isolated lab, so they favour catching the
attack over being precise. On a real network some would be far too noisy — a
single SYN-scan rule that fires on 30 SYNs in 5 seconds would alert on ordinary
traffic. That gap between "works in the lab" and "survives production" is exactly
what **rule tuning** is, and it is a real SOC skill. When you write up each alert,
note whether the rule would cause false positives in production and how you would
tighten it (thresholds, `flow` state, narrowing the content match). That
commentary is worth as much to an interviewer as the detection itself.

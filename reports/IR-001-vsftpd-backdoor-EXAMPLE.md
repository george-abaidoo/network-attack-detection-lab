# Tier 1 Triage Report — vsftpd 2.3.4 Backdoor

> **This is a worked example** showing the level of detail expected. Replace the
> bracketed values with your own figures once you have run the lab. The IPs,
> times and screenshot name below are placeholders.

| Field | Value |
|---|---|
| **Report ID** | IR-001 |
| **Analyst** | George Abaidoo |
| **Date / time (UTC)** | 2026-01-05 14:32 |
| **Source IP** | 192.168.56.101 (Kali) |
| **Destination IP** | 192.168.56.102 (Metasploitable 2) |
| **Snort SID** | 1000006, then 1000007 |
| **Alert message** | vsftpd 2.3.4 backdoor trigger; backdoor shell port 6200 access |

## 1. Summary
Two linked alerts fired within one second: a crafted FTP username reaching the
target on port 21, immediately followed by an inbound connection to port 6200.
Confirmed **true positive** — the host's FTP backdoor was triggered and a shell
was opened. Escalating to Tier 2.

## 2. Detection
- **Rule that fired:** `alert tcp !$HOME_NET any -> $HOME_NET 21 (msg:"LAB Exploit - vsftpd 2.3.4 backdoor trigger"; content:"USER "; content:"|3a 29|"; ...)`
- **Why it fired:** an FTP `USER` command carried the byte sequence `3a 29`
  (the characters `:)`), the known trigger for this version's backdoor. SID
  1000007 then fired on a new session to port 6200.

## 3. Verification (Wireshark)
- **Filter used:** `ftp || tcp.port == 6200`
- **What the packets show:** Following the FTP stream shows `USER backdoor:)`.
  A separate TCP session to port 6200 completes its handshake and carries
  interactive text, confirming a live shell rather than a failed attempt.
- **Screenshot:** `screenshots/ir-001-vsftpd-stream.png`

## 4. Assessment
- **True positive / False positive:** True positive.
- **Severity:** **Critical.** The attacker gained a root shell with no
  credentials.
- **MITRE ATT&CK technique:** T1190 Exploit Public-Facing Application.
- **Reasoning:** Both halves of the attack are present — the trigger *and* the
  resulting shell connection. This is a completed remote compromise at the
  highest privilege level, not a probe.

## 5. Recommended action
- **Tier 1 decision:** Escalate to Tier 2 immediately.
- **Escalation note:** "Confirmed vsftpd 2.3.4 backdoor on 192.168.56.102.
  Trigger from 192.168.56.101 at 14:32 UTC, shell established on port 6200 in the
  same second. Root-level, unauthenticated. Recommend isolating the host and
  checking for persistence and lateral movement from it."

## 6. Defensive recommendation
Remove this build of vsftpd — the backdoor only exists in a tampered 2.3.4
package. More broadly: install software only from signed, verified sources, and
block inbound FTP from untrusted networks at the firewall so the service isn't
reachable to be triggered.

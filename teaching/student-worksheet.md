# Student Worksheet — Detecting Attacks with Snort

Name: _______________________    Date: _______________

You have already learned to *attack* Metasploitable 2. Today you sit on the other
side: you are the SOC analyst watching the network. For each attack your lab
partner runs, your job is to **detect it, prove it, and decide what to do.**

Fill in one row per attack. Attach your Snort console screenshot and one Wireshark
screenshot per confirmed alert.

| # | Attack run | Snort alert? (Y/N) | SID | True or false positive? | Severity | What in the packets proved it |
|---|---|---|---|---|---|---|
| 1 | ICMP ping sweep | | | | | |
| 2 | SYN port scan | | | | | |
| 3 | XMAS / NULL scan | | | | | |
| 4 | vsftpd backdoor | | | | | |
| 5 | Samba usermap | | | | | |
| 6 | distcc | | | | | |
| 7 | Java RMI | | | | | |
| 8 | SSH brute force | | | | | |
| 9 | DVWA web attacks | | | | | |

## Questions

1. One attack above produced **no alert**. Which one, and why is "we attacked it
   and nothing fired" an important thing for a SOC to know?

   _______________________________________________________________

2. Pick the SYN scan rule. On a real company network, why would this rule be too
   noisy, and what one change would you make to it?

   _______________________________________________________________

3. For the attack you rated most severe, write the one-line escalation note you
   would hand to a senior analyst.

   _______________________________________________________________

4. For any one attack, name the single defensive control (patch, firewall rule,
   MFA, input validation, segmentation) that would have stopped it, and say why.

   _______________________________________________________________

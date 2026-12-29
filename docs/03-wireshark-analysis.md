# 03 – Verifying Alerts in Wireshark

A Snort alert tells you *something* matched a rule. Wireshark tells you *what
actually happened on the wire*. Confirming an alert against the packets is the
core Tier 1 skill: is this a true positive, or did the rule misfire?

Open each `.pcap` you captured (**File → Open**) and use the display filters below.

## Useful display filters

| You want to see | Filter |
|---|---|
| Only traffic to/from the target | `ip.addr == 192.168.56.102` |
| Only SYN packets (scan evidence) | `tcp.flags.syn == 1 && tcp.flags.ack == 0` |
| XMAS scan packets | `tcp.flags.fin==1 && tcp.flags.push==1 && tcp.flags.urg==1` |
| NULL scan packets | `tcp.flags == 0x000` |
| ICMP (ping sweep) | `icmp` |
| FTP commands (vsftpd backdoor) | `ftp` |
| Traffic to the backdoor port | `tcp.port == 6200` |
| SSH connection attempts (Hydra) | `tcp.port == 22 && tcp.flags.syn == 1` |
| HTTP requests (DVWA) | `http.request` |

## What to confirm for each alert type

**Port scan (SID 1000002).** With the SYN filter on, you should see one source IP
sending SYNs to a long sequence of destination ports, each getting a RST (closed)
or SYN/ACK (open) back. That fan-out across ports *is* the scan. A handful of SYNs
to one port is normal traffic, not a scan — that distinction is what you write in
the report.

**vsftpd backdoor (SID 1000006/1000007).** Follow the FTP stream
(**right-click a packet → Follow → TCP Stream**). You should see a `USER` command
whose value ends in `:)`. Then a *separate* TCP session opens to port 6200. Seeing
both halves — the trigger and the shell connection — is what turns "a rule fired"
into "confirmed compromise, escalate."

**SSH brute force (SID 1000005).** Count the connection attempts to port 22 from
one source in a few seconds. Many rapid attempts = brute force. In an encrypted SSH
session you can't read the passwords, and you don't need to; the *pattern and rate*
are the evidence.

**Web attacks (SID 1000010–1000012).** Follow the HTTP stream and read the request
line. You'll see the injected payload sitting in a URL parameter where a normal
value should be. That the server returned `200 OK` with a full result tells you the
injection worked.

## Turning this into evidence

For each confirmed alert, take one screenshot that shows the payload or the pattern
clearly, and save it in [`../screenshots/`](../screenshots/) named for the scenario.
Those screenshots are what make the triage reports credible to anyone reading your
GitHub — including an interviewer.

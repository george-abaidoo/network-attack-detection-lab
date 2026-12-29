# 01 – Lab Setup

Three virtual machines on one VirtualBox host-only network. Nothing in the lab can reach the internet.

| VM | Role | Suggested resources |
|---|---|---|
| Kali Linux | Attacker | 2 CPU, 2–4 GB RAM |
| Metasploitable 2 | Vulnerable target | 1 CPU, 512 MB–1 GB RAM |
| Ubuntu Server 24.04 LTS | Snort IDS sensor | 2 CPU, 2 GB RAM |

## 1. Create the host-only network

1. VirtualBox → **File → Tools → Network Manager → Host-only Networks**.
2. Create (or reuse) a network such as `vboxnet0` / `VirtualBox Host-Only Ethernet Adapter`, with IPv4 `192.168.56.1/24` and the DHCP server enabled.

## 2. Attach the VMs

For **each** VM: Settings → Network → Adapter 1 → **Attached to: Host-only Adapter** → choose the network above.

For the **Ubuntu sensor only**, also set:
- Adapter 1 → Advanced → **Promiscuous Mode: Allow All**

Without promiscuous mode the sensor only sees its own traffic and can't watch the attack between Kali and Metasploitable.

> **Installing Snort:** the sensor needs internet access once, to install packages. Temporarily add **Adapter 2 = NAT**, install the packages, then **disable Adapter 2** before running any attacks.

## 3. Find each machine's IP

```bash
ip a            # Kali and Ubuntu
ifconfig        # Metasploitable 2 (login msfadmin / msfadmin)
```

Record them here:

| VM | Interface | IP |
|---|---|---|
| Kali | eth0 | |
| Metasploitable 2 | eth0 | |
| Ubuntu sensor | (e.g. enp0s3) | |

Check that the machines can reach each other: `ping <metasploitable-ip>` from Kali.

## 4. Install Snort on the Ubuntu sensor

```bash
sudo apt update
sudo apt install -y snort tcpdump
```

When the installer asks for the **address range of the local network**, enter `192.168.56.0/24`. (To change it later: `sudo dpkg-reconfigure snort`, or edit `ipvar HOME_NET` in `/etc/snort/snort.conf`.)

Check the version:

```bash
snort -V
```

## 5. Load the custom rules

Copy [`rules/local.rules`](../rules/local.rules) from this repo to the sensor:

```bash
sudo cp local.rules /etc/snort/rules/local.rules
```

Make sure `/etc/snort/snort.conf` contains this line (Ubuntu includes it by default):

```
include $RULE_PATH/local.rules
```

**Optional but recommended for clear lab results:** comment out the other `include $RULE_PATH/...` lines so that only your rules fire. Re-enable them later to compare your rules with the community ruleset.

## 6. Test the configuration

```bash
sudo snort -T -c /etc/snort/snort.conf -i enp0s3
```

Look for `Snort successfully validated the configuration!` If a rule has a syntax error, Snort prints the file and line number.

## 7. Run Snort

Print alerts to the screen while you attack (good for screenshots):

```bash
sudo snort -A console -q -c /etc/snort/snort.conf -i enp0s3
```

Or log alerts to a file for the Python parser:

```bash
mkdir -p ~/snort-logs
sudo snort -A fast -q -c /etc/snort/snort.conf -i enp0s3 -l ~/snort-logs
# alerts are written to ~/snort-logs/alert
```

## 8. Capture packets at the same time

In a second terminal on the sensor:

```bash
sudo tcpdump -i enp0s3 -w ~/scenario-02-syn-scan.pcap
```

Stop with `Ctrl+C` after each scenario. Copy the `.pcap` to your host and open it in Wireshark (see [03-wireshark-analysis.md](03-wireshark-analysis.md)).

## Snapshot!

Once everything works, take a VirtualBox snapshot of all three VMs (`clean-baseline`). Exploits can break Metasploitable services. Restoring the snapshot puts the lab back in its starting state.

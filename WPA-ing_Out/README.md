# WPA-ing Out

**Category:** Forensics  
**Difficulty:** Easy  
**Platform:** CyLab Academy  
**Tools Used:** Wireshark, Aircrack-ng, RockYou Wordlist

## Objective

Investigate the provided PCAP file to identify wireless network traffic, locate a WPA handshake, and recover the Wi-Fi password using a dictionary attack with the `rockyou.txt` wordlist.

## Step-by-Step Investigation

### 1. Download the PCAP File

Download the challenge PCAP file:

```bash
wget -O wpa-ing_out.pcap "https://challenge-files.cylabacademy.net/library/14d2e2f2da78ce901cceaff734ed2bca4555097ceb52f486e7836a799b411adc/wpa-ing_out.pcap"
```

Navigate to the Downloads directory:

```bash
cd ~/Downloads
```

### 2. Analyze the PCAP Using Wireshark

Open the capture file in Wireshark:

```bash
wireshark wpa-ing_out.pcap
```

Applied the following display filter to identify wireless network traffic:

```text
wlan
```

Looked for IEEE 802.11 packets and WPA-related authentication traffic.

To identify EAPOL handshake packets, applied:

```text
eapol
```

These packets are associated with the WPA four-way handshake, which can be used for offline password verification.

### 3. Prepare the RockYou Wordlist

Checked the availability of the RockYou wordlist:

```bash
ls /usr/share/wordlists/
```

If the wordlist was compressed, extracted it using:

```bash
sudo gzip -dk /usr/share/wordlists/rockyou.txt.gz
```

The extracted wordlist was available at:

```text
/usr/share/wordlists/rockyou.txt
```

### 4. Crack the WPA Password Using Aircrack-ng

Executed Aircrack-ng against the captured wireless traffic using the RockYou wordlist:

```bash
aircrack-ng -w /usr/share/wordlists/rockyou.txt wpa-ing_out.pcap
```

Aircrack-ng successfully identified the wireless network and detected an available WPA handshake.

**Observed Output:**

```text
BSSID              ESSID          Encryption

00:5F:67:4F:6A:1A  Gone_Surfing   WPA (1 handshake)
```

Aircrack-ng started testing password candidates from the wordlist.

After testing 1,395 keys, the password was successfully recovered.

**Cracking Result:**

```text
KEY FOUND! [ mickeymouse ]
```

### 5. Identify the Flag

The recovered Wi-Fi password was:

```text
mickeymouse
```

The challenge required the flag in the `academy{XXXXXX}` format.

## Final Flag

```text
academy{mickeymouse}
```

## Key Takeaways

- Understood IEEE 802.11 wireless traffic analysis.
- Learned to identify WPA four-way handshake packets using Wireshark.
- Practiced offline WPA password cracking with Aircrack-ng.
- Used the RockYou wordlist to perform a dictionary attack.
- Understood why weak and commonly used Wi-Fi passwords are vulnerable to dictionary attacks.

**Challenge Status:** Completed
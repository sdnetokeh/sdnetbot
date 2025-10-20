# Quick Reference - WProxy MikroTik Troubleshooting

## 🚀 Command Cepat untuk Troubleshooting

### 1️⃣ Cek Status Web Proxy
```bash
/ip proxy print detail
/ip proxy connections print
```

### 2️⃣ Identifikasi Device Bermasalah
```bash
# Cek IP 160.22.22.89
/ip arp print where address=160.22.22.89
/ip dhcp-server lease print where address=160.22.22.89
/ip firewall connection print where src-address=160.22.22.89
```

### 3️⃣ Analisis Port Mencurigakan (64874/64875)
```bash
/ip firewall connection print where dst-port=64874
/ip firewall connection print where dst-port=64875
/tool torch interface=bridge1 port=64874
```

### 4️⃣ Monitor Bandwidth Real-time
```bash
/tool torch interface=bridge1 src-address=160.22.22.89
/tool bandwidth-test [remote-ip] duration=30s
```

### 5️⃣ Disable Web Proxy (Emergency)
```bash
/ip proxy set enabled=no
```

### 6️⃣ Block Suspicious Ports
```bash
/ip firewall filter add chain=forward protocol=tcp dst-port=64874-64875 action=drop comment="Block suspicious ports"
```

### 7️⃣ Isolate Device (Temporary)
```bash
/ip firewall filter add chain=forward src-address=160.22.22.89 action=drop comment="Isolate suspicious device"
```

### 8️⃣ Rate Limit Device
```bash
/queue simple add name="limit-suspicious" target=160.22.22.89/32 max-limit=1M/1M
```

---

## 🔍 Interpretasi Remote IPs dari Screenshot

| Remote IP | Provider | Kemungkinan Fungsi | Status |
|-----------|----------|-------------------|---------|
| 13.35.37.91 | AWS CloudFront | CDN (legitimate) | ✅ Normal |
| 3.33.252.61 | AWS | Cloud service | ✅ Normal |
| 34.0.0.246 | Google Cloud | Cloud service | ✅ Normal |
| 8.217.198.212 | Alibaba Cloud | Bisa VPS/Proxy | ⚠️ Perlu cek |
| 74.125.130.94 | Google | Google services | ✅ Normal |
| 206.189.44.8 | DigitalOcean | VPS (sering untuk proxy/VPN) | ⚠️ Perlu cek |
| 92.223.55.95 | Unknown | Perlu whois | 🔴 Cek segera |
| 172.18.x.x | Private | Docker/Container network | ⚠️ Internal |

---

## ⚠️ Red Flags yang Perlu Diwaspadai

1. ✅ **Port 64874/64875** - Port ini TIDAK STANDAR
   - Cek dengan: `netstat -tulpn | grep 64874` (di device client)
   - Bisa jadi torrent, P2P, atau malware

2. ✅ **Banyak koneksi ke cloud providers**
   - Normal jika menggunakan cloud apps (Office 365, Google Workspace)
   - Mencurigakan jika terlalu banyak & bandwidth tinggi

3. ✅ **IP 160.22.22.89 sangat aktif**
   - Scan device ini dengan antivirus
   - Cek process yang running
   - Review aplikasi yang terinstall

4. ✅ **IP Private 172.17.x.x**
   - Biasanya Docker network range
   - Cek apakah ada container yang routing via proxy

---

## 🛠️ Tools untuk Analisis Lebih Lanjut

### Online Tools:
- **AbuseIPDB**: https://www.abuseipdb.com/
- **VirusTotal**: https://www.virustotal.com/
- **IPVoid**: https://www.ipvoid.com/
- **Whois Lookup**: https://who.is/

### MikroTik Tools:
```bash
/tool torch              # Real-time traffic monitoring
/tool bandwidth-test     # Test bandwidth
/tool ping               # Test connectivity
/tool traceroute         # Trace route to destination
/log print               # View system logs
```

### Client-side Checks (Windows):
```cmd
netstat -ano | findstr 64874
netstat -ano | findstr 64875
tasklist /FI "PID eq [PID]"
```

### Client-side Checks (Linux):
```bash
netstat -tulpn | grep 64874
ss -tupn | grep 64874
lsof -i :64874
ps aux | grep [PID]
```

---

## 📊 Normal vs Suspicious Traffic

### ✅ NORMAL:
- Port 80, 443 (HTTP/HTTPS)
- Port 53 (DNS)
- Port 123 (NTP)
- Koneksi ke CDN (CloudFront, Cloudflare, Akamai)
- Traffic pattern stabil

### 🔴 SUSPICIOUS:
- Port tinggi & tidak umum (64874, 64875)
- Koneksi ke banyak IP berbeda secara simultan
- Bandwidth usage ekstrem
- Koneksi ke IP dengan reputasi buruk (cek AbuseIPDB)
- Traffic pattern tidak normal (spike mendadak)

---

## 🎯 Action Plan

### Prioritas 1 (IMMEDIATE):
- [ ] Identifikasi device dengan IP 160.22.22.89
- [ ] Scan device dengan antivirus
- [ ] Cek port 64874/64875 - aplikasi apa yang menggunakan?

### Prioritas 2 (URGENT):
- [ ] Review konfigurasi web proxy
- [ ] Enable firewall logging
- [ ] Block port mencurigakan jika tidak diperlukan

### Prioritas 3 (IMPORTANT):
- [ ] Setup monitoring & alerting
- [ ] Implement rate limiting
- [ ] Security hardening MikroTik

### Prioritas 4 (LONG-TERM):
- [ ] Network segmentation (VLAN)
- [ ] Regular security audit
- [ ] Update RouterOS

---

## 📞 Need Help?

Jika masih bingung atau butuh bantuan lebih lanjut:
1. Screenshot hasil command troubleshooting
2. Export config MikroTik: `/export file=config-backup`
3. Cek forum MikroTik: https://forum.mikrotik.com/
4. Dokumentasi resmi: https://wiki.mikrotik.com/

---

**Last Updated**: 2025-10-20

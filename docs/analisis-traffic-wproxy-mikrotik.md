# Analisis Traffic WProxy di IP Service List MikroTik

## 📊 Ringkasan Temuan

Berdasarkan screenshot IP Service List MikroTik yang Anda berikan, terlihat **banyak koneksi aktif melalui service `wproxy`** (Web Proxy) dengan pola traffic yang mencurigakan.

---

## 🔍 Identifikasi Traffic

### **Karakteristik Traffic yang Terdeteksi:**

1. **Service Name**: `wproxy` (Web Proxy MikroTik)
2. **Local IP**: Mayoritas `160.22.22.89` dan beberapa `34.0.0.1`, `172.17.x.x`
3. **Remote IPs**: 
   - `13.35.37.91` (AWS CloudFront)
   - `3.33.252.61` (AWS)
   - `34.0.0.246` (Google Cloud)
   - `8.217.198.212` (Alibaba Cloud)
   - `172.18.x.x` (Private network ranges)
   - `74.125.130.94` (Google)
   - `206.189.44.8` (DigitalOcean)
   - `92.223.55.95`
   - `47.73.155.58`

4. **Ports yang Digunakan**:
   - Port 64874, 64875 (Sangat banyak - **mencurigakan**)
   - Port 58034, 45798, 40968, 40974, 56468, 3125, 34598, 47436, 40996

---

## ⚠️ Kenapa Ada WProxy di IP Service List?

### **Penjelasan WProxy:**

**WProxy (Web Proxy)** adalah service bawaan MikroTik RouterOS yang berfungsi sebagai:
- HTTP/HTTPS proxy server
- Cache web content
- Filter konten web
- Redirect traffic HTTP/HTTPS

### **Penyebab Munculnya Banyak Koneksi WProxy:**

#### ✅ **Skenario Normal:**
1. **Web Proxy Aktif & Dikonfigurasi**
   - Admin sengaja mengaktifkan web proxy untuk caching atau filtering
   - User di jaringan menggunakan proxy untuk browsing
   
2. **Transparent Proxy**
   - MikroTik dikonfigurasi sebagai transparent proxy (redirect otomatis traffic HTTP/HTTPS)
   - User tidak perlu setting proxy manual

#### ⚠️ **Skenario Mencurigakan (PERLU PERHATIAN):**

1. **Port 64874/64875 Digunakan Berulang Kali**
   - Port ini **BUKAN port standar HTTP (80/443)**
   - Bisa jadi aplikasi P2P, torrent, atau malware
   - Atau ada service custom yang menggunakan proxy

2. **Traffic ke Cloud Provider (AWS, GCP, Alibaba)**
   - Bisa jadi legitimate (aplikasi cloud, CDN)
   - Atau bisa jadi traffic botnet, proxy chain, atau data exfiltration

3. **Jumlah Koneksi Sangat Banyak**
   - Indikasi ada device/user yang melakukan:
     - Download/upload heavy
     - Botnet activity
     - Crypto mining pool connections
     - Proxy abuse

4. **IP Private 172.17.x.x**
   - Biasanya Docker container range
   - Kemungkinan ada container/aplikasi yang routing via proxy

---

## 🛡️ Analisis Keamanan

### **Potensi Masalah:**

| Indikator | Risiko | Keterangan |
|-----------|--------|------------|
| Port 64874/64875 | 🔴 TINGGI | Port tidak standar, sering digunakan malware/botnet |
| Multiple cloud IPs | 🟡 SEDANG | Bisa legitimate atau command & control server |
| Banyak koneksi simultan | 🟡 SEDANG | High bandwidth usage, perlu monitoring |
| IP DigitalOcean/Alibaba | 🟡 SEDANG | Sering digunakan untuk VPN/proxy illegal |

---

## 🔧 Langkah Troubleshooting

### **1. Cek Konfigurasi Web Proxy**

```bash
# Login ke MikroTik via SSH atau Winbox
/ip proxy print detail
```

Periksa:
- Apakah proxy enabled?
- Port berapa yang digunakan?
- Cache size berapa?
- Access control seperti apa?

### **2. Identifikasi Device yang Menggunakan Proxy**

```bash
# Lihat koneksi aktif per IP
/ip proxy connections print
/ip proxy access print

# Cek traffic per IP
/tool torch interface=bridge1 src-address=160.22.22.89
```

### **3. Analisis Port 64874/64875**

```bash
# Cek firewall connection tracking
/ip firewall connection print where dst-port=64874
/ip firewall connection print where dst-port=64875

# Lihat ke mana traffic ini pergi
/tool torch interface=ether1 port=64874
```

### **4. Cek Device dengan IP 160.22.22.89**

```bash
# Lihat MAC address
/ip arp print where address=160.22.22.89

# Cek DHCP lease
/ip dhcp-server lease print where address=160.22.22.89

# Cek connection tracking
/ip firewall connection print where src-address=160.22.22.89
```

### **5. Analisis Traffic ke Remote IPs**

```bash
# Whois lookup untuk remote IPs
# (dari komputer/server lain)
whois 8.217.198.212
whois 206.189.44.8
whois 92.223.55.95

# Atau gunakan online tools:
# https://who.is
# https://www.abuseipdb.com
```

---

## 🚨 Rekomendasi Tindakan

### **Immediate Actions:**

1. **Disable Web Proxy Sementara (jika tidak digunakan)**
   ```bash
   /ip proxy set enabled=no
   ```

2. **Block Port 64874/64875 jika tidak diperlukan**
   ```bash
   /ip firewall filter add chain=forward protocol=tcp dst-port=64874-64875 action=drop comment="Block suspicious ports"
   /ip firewall filter add chain=forward protocol=udp dst-port=64874-64875 action=drop comment="Block suspicious ports"
   ```

3. **Isolasi Device 160.22.22.89**
   ```bash
   # Temporary block
   /ip firewall filter add chain=forward src-address=160.22.22.89 action=drop comment="Isolate suspicious device"
   ```

4. **Enable Logging**
   ```bash
   /ip proxy set max-cache-size=none
   /ip firewall filter add chain=forward src-address=160.22.22.89 action=log log-prefix="Suspicious-160.22.22.89"
   ```

### **Long-term Actions:**

1. **Implementasi Proper Firewall Rules**
   - Whitelist aplikasi yang boleh menggunakan proxy
   - Block outgoing connections ke port non-standar
   - Rate limiting per IP

2. **Monitoring & Alerting**
   - Setup SNMP monitoring
   - Alert jika bandwidth usage abnormal
   - Regular check IP reputation (AbuseIPDB, VirusTotal)

3. **Security Hardening**
   - Update RouterOS ke versi terbaru
   - Disable services yang tidak digunakan
   - Implement strict access control
   - Enable firewall logging

4. **Network Segmentation**
   - Pisahkan network user dari server/critical systems
   - Implement VLAN
   - Setup proper routing policy

---

## 📝 Kesimpulan

**Traffic wproxy yang Anda lihat kemungkinan besar disebabkan oleh:**

1. ✅ Web Proxy MikroTik yang aktif (normal jika dikonfigurasi)
2. ⚠️ Ada device (160.22.22.89) yang melakukan koneksi ke banyak cloud servers
3. 🔴 **Port 64874/64875 sangat mencurigakan** - perlu investigasi lebih lanjut
4. 🟡 Traffic pattern menunjukkan kemungkinan:
   - Application yang menggunakan cloud services (legitimate)
   - Atau malware/botnet activity (perlu scan)

**Prioritas:**
1. Identifikasi device dengan IP 160.22.22.89
2. Scan device tersebut dengan antivirus/antimalware
3. Analisis port 64874/64875 (apa aplikasinya?)
4. Review konfigurasi web proxy MikroTik
5. Implement firewall rules untuk block traffic mencurigakan

---

## 📚 Referensi

- [MikroTik Web Proxy Documentation](https://wiki.mikrotik.com/wiki/Manual:IP/Proxy)
- [MikroTik Security Best Practices](https://wiki.mikrotik.com/wiki/Manual:Securing_Your_Router)
- [Check IP Reputation - AbuseIPDB](https://www.abuseipdb.com/)
- [Port Number Reference](https://www.speedguide.net/ports.php)

---

**Dibuat**: 2025-10-20  
**Branch**: cursor/analisis-traffic-wproxy-mikrotik-7744

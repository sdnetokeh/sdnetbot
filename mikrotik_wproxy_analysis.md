# Analisis wproxy MikroTik - Rekomendasi Keamanan

## Langkah-langkah yang Disarankan:

### 1. Verifikasi Kebutuhan Web Proxy
- Cek apakah web proxy memang diperlukan di jaringan Anda
- Jika tidak diperlukan, **SEGERA NONAKTIFKAN**

### 2. Cara Menonaktifkan Web Proxy
```bash
# Via CLI MikroTik
/ip proxy set enabled=no

# Atau via Winbox:
# IP > Web Proxy > Settings > Uncheck "Enabled"
```

### 3. Jika Web Proxy Diperlukan, Lakukan Hardening:

#### a. Batasi Akses IP
```bash
# Batasi akses hanya dari IP tertentu
/ip service set wproxy address=192.168.1.0/24
```

#### b. Konfigurasi Access Control List
```bash
# Tambahkan ACL di web proxy
/ip proxy access add action=deny src-address=!192.168.1.0/24
```

#### c. Set Authentication
```bash
# Aktifkan authentication
/ip proxy set parent-proxy-auth=yes
```

### 4. Monitoring dan Audit

#### Check Active Connections
```bash
/ip proxy connections print
```

#### Check Proxy Statistics
```bash
/ip proxy print stats
```

#### Monitor Log
```bash
/log print where topics~"proxy"
```

### 5. Firewall Rules untuk Proteksi Tambahan
```bash
# Drop akses wproxy dari WAN
/ip firewall filter add chain=input protocol=tcp dst-port=8080 in-interface=ether1-WAN action=drop

# Limit connection rate
/ip firewall filter add chain=input protocol=tcp dst-port=8080 \
    connection-limit=10,32 action=drop comment="Limit proxy connections"
```

## Indikator Kemungkinan Compromise:

1. **Volume Traffic Abnormal**: 
   - Total traffic mencapai ratusan GB (terlihat di kolom TLS Ver dan Max Ses)
   - Perlu investigasi lebih lanjut

2. **Banyak Port Dinamis**:
   - Menunjukkan aktivitas proxy yang sangat tinggi
   - Bisa jadi normal atau indikasi abuse

3. **Remote IP Pattern**:
   - Semua menggunakan IP 160.22.22.89 (kemungkinan IP publik)
   - Perlu dicek apakah ini IP legitimate

## Langkah Investigasi Lanjutan:

### 1. Check Proxy Cache
```bash
/ip proxy cache print
```

### 2. Check Connection Details
```bash
/ip proxy connections print detail
```

### 3. Analyze Traffic Pattern
```bash
/tool torch interface=all src-address=0.0.0.0/0 port=any
```

### 4. Review System Log
```bash
/log print where time > [/system clock get date]
```

## Kesimpulan:

Keberadaan banyak wproxy service dengan port dinamis menunjukkan:
1. Web proxy MikroTik sedang aktif dan memproses banyak koneksi
2. Kemungkinan misconfiguration yang membuka akses proxy ke publik
3. Perlu segera dilakukan hardening dan pembatasan akses

**PRIORITAS TINGGI**: 
- Jika proxy tidak diperlukan → NONAKTIFKAN SEGERA
- Jika diperlukan → BATASI AKSES dan MONITOR KETAT

## Script Quick Fix:
```bash
# Emergency disable all wproxy
/ip service set wproxy disabled=yes

# Or completely disable web proxy
/ip proxy set enabled=no

# Clear proxy cache
/ip proxy cache clear

# Reset connections
/ip proxy connections remove [find]
```
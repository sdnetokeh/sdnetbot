# Bot WhatsApp Customer Service dengan n8n

Proyek ini adalah implementasi bot WhatsApp untuk customer service menggunakan n8n sebagai platform otomatisasi workflow dan WhatsApp gateway untuk konektivitas.

---

## 🚨 Tambahan: Analisis Traffic MikroTik WProxy

### Dokumentasi baru untuk analisis traffic WProxy MikroTik:
- 📄 **[Analisis Traffic WProxy MikroTik](./docs/analisis-traffic-wproxy-mikrotik.md)** - Analisis lengkap traffic wproxy dan troubleshooting
- 📄 **[Quick Reference WProxy](./docs/quick-reference-wproxy.md)** - Command cepat troubleshooting
- 🔧 **[Script MikroTik Proxy Checker](./scripts/mikrotik-proxy-checker.rsc)** - Script untuk troubleshooting proxy traffic
- 🛡️ **[Script Block Suspicious Traffic](./scripts/block-suspicious-traffic.rsc)** - Script untuk block traffic mencurigakan

**Temuan Utama:**
- Traffic wproxy yang tinggi terdeteksi di IP Service List
- Port 64874/64875 (non-standar) mencurigakan dan perlu investigasi
- Device dengan IP 160.22.22.89 memiliki koneksi aktif yang tinggi
- Multiple koneksi ke cloud providers (AWS, GCP, Alibaba, DigitalOcean)

**Action yang Disarankan:**
1. Identifikasi device dengan IP 160.22.22.89
2. Analisis port 64874/64875 - cek aplikasi yang menggunakan
3. Review konfigurasi web proxy MikroTik
4. Implementasi firewall rules dan monitoring

---

## Prasyarat

- Node.js (versi 14 atau lebih baru)
- n8n terinstal
- Akun WhatsApp Business API atau gateway WhatsApp
- Akses ke internet

## Instalasi

1. Clone repositori ini
2. Instal n8n jika belum terinstal:
   ```
   npm install n8n -g
   ```
3. Siapkan kredensial WhatsApp gateway di n8n
4. Import workflow n8n dari file `workflows/customer-service-bot.json`

## Struktur Proyek

- `workflows/` - Berisi file workflow n8n
- `templates/` - Template pesan respons
- `config/` - File konfigurasi
- `docs/` - Dokumentasi tambahan (termasuk analisis MikroTik)
- `scripts/` - Script MikroTik untuk troubleshooting

## Penggunaan

1. Jalankan n8n dengan perintah:
   ```
   n8n start
   ```
2. Akses dashboard n8n di `http://localhost:5678`
3. Aktifkan workflow customer service bot
4. Konfigurasikan webhook WhatsApp gateway untuk mengarah ke endpoint n8n

## Fitur Bot

- Menyapa pelanggan baru
- Menjawab pertanyaan umum
- Menangani permintaan dukungan
- Eskalasi ke agen manusia jika diperlukan
- Menyimpan riwayat percakapan

## Konfigurasi

Konfigurasi bot dapat diubah melalui file `config/bot-config.json` atau langsung melalui antarmuka n8n. 
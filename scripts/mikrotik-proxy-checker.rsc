# MikroTik Web Proxy Traffic Checker Script
# File: mikrotik-proxy-checker.rsc
# Deskripsi: Script untuk troubleshooting dan monitoring web proxy traffic
# Cara menggunakan: Copy-paste ke MikroTik Terminal atau upload via FTP

# ============================================
# 1. CEK STATUS WEB PROXY
# ============================================
:log info "=== CHECKING WEB PROXY STATUS ==="
/ip proxy print detail

# ============================================
# 2. CEK KONEKSI PROXY AKTIF
# ============================================
:log info "=== ACTIVE PROXY CONNECTIONS ==="
/ip proxy connections print detail

# ============================================
# 3. CEK KONEKSI KE PORT 64874 dan 64875
# ============================================
:log info "=== CHECKING SUSPICIOUS PORTS 64874-64875 ==="
/ip firewall connection print where dst-port=64874
/ip firewall connection print where dst-port=64875

# ============================================
# 4. CEK DEVICE DENGAN IP 160.22.22.89
# ============================================
:log info "=== CHECKING DEVICE 160.22.22.89 ==="
/ip arp print where address=160.22.22.89
/ip dhcp-server lease print where address=160.22.22.89
/ip firewall connection print where src-address=160.22.22.89

# ============================================
# 5. CEK TOP BANDWIDTH USERS
# ============================================
:log info "=== TOP BANDWIDTH USERS ==="
/tool torch interface=bridge1 duration=10

# ============================================
# 6. EXPORT CURRENT CONFIGURATION
# ============================================
:log info "=== EXPORTING CONFIGURATION ==="
/export file=proxy-check-config

# ============================================
# 7. CEK FIREWALL RULES TERKAIT PROXY
# ============================================
:log info "=== FIREWALL RULES ==="
/ip firewall filter print where chain=forward and (dst-port=8080 or dst-port=3128 or dst-port=64874 or dst-port=64875)

# ============================================
# 8. SUMMARY LOG
# ============================================
:log warning "MikroTik Proxy Check Completed - Review logs for details"

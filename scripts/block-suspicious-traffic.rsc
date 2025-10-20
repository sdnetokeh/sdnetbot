# MikroTik - Block Suspicious Traffic Script
# File: block-suspicious-traffic.rsc
# Deskripsi: Script untuk block traffic mencurigakan yang terdeteksi
# PERHATIAN: Review dan test di lab environment dulu sebelum production!

# ============================================
# OPTION 1: DISABLE WEB PROXY (TEMPORARY)
# ============================================
# Uncomment jika ingin disable web proxy sementara
# /ip proxy set enabled=no
# :log warning "Web Proxy has been DISABLED temporarily"

# ============================================
# OPTION 2: BLOCK SUSPICIOUS PORTS 64874-64875
# ============================================
:log info "Adding firewall rules to block ports 64874-64875..."

# Block outgoing connections to port 64874-64875
/ip firewall filter add \
    chain=forward \
    protocol=tcp \
    dst-port=64874-64875 \
    action=drop \
    comment="Block suspicious ports 64874-64875 TCP" \
    log=yes \
    log-prefix="BLOCKED-PORT-64874"

/ip firewall filter add \
    chain=forward \
    protocol=udp \
    dst-port=64874-64875 \
    action=drop \
    comment="Block suspicious ports 64874-64875 UDP" \
    log=yes \
    log-prefix="BLOCKED-PORT-64874"

# ============================================
# OPTION 3: ISOLATE SUSPICIOUS DEVICE (160.22.22.89)
# ============================================
# PERHATIAN: Ini akan memblock semua traffic dari IP ini!
# Uncomment hanya jika sudah yakin device ini bermasalah

# /ip firewall filter add \
#     chain=forward \
#     src-address=160.22.22.89 \
#     action=drop \
#     comment="Isolate suspicious device 160.22.22.89" \
#     log=yes \
#     log-prefix="BLOCKED-DEVICE-160.22.22.89"

# ============================================
# OPTION 4: RATE LIMIT SUSPICIOUS DEVICE
# ============================================
# Alternative: Rate limit instead of full block

/queue simple add \
    name="limit-160.22.22.89" \
    target=160.22.22.89/32 \
    max-limit=1M/1M \
    comment="Rate limit suspicious device"

:log warning "Rate limit applied to 160.22.22.89 (1Mbps)"

# ============================================
# OPTION 5: ENABLE LOGGING FOR MONITORING
# ============================================
:log info "Adding logging rules for suspicious traffic..."

/ip firewall filter add \
    chain=forward \
    src-address=160.22.22.89 \
    action=log \
    log-prefix="MONITOR-160.22.22.89" \
    comment="Monitor traffic from suspicious device"

# ============================================
# OPTION 6: BLOCK KNOWN MALICIOUS IPs (Example)
# ============================================
# Tambahkan IP yang sudah dicek dan terbukti malicious
# Contoh format:

# /ip firewall address-list add \
#     list=blacklist \
#     address=8.217.198.212 \
#     comment="Suspicious Alibaba Cloud IP"

# /ip firewall filter add \
#     chain=forward \
#     dst-address-list=blacklist \
#     action=drop \
#     comment="Block blacklisted IPs" \
#     log=yes \
#     log-prefix="BLOCKED-BLACKLIST"

# ============================================
# SUMMARY
# ============================================
:log warning "Security rules have been applied - Monitor logs for effectiveness"
:log info "To view logs: /log print where message~\"BLOCKED\""
:log info "To remove rules: /ip firewall filter remove [find comment~\"suspicious\"]"

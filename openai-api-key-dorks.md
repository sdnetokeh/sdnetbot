# Dork Pencarian OpenAI API Key yang Terpapar

## ⚠️ PERINGATAN PENTING
**Gunakan dork ini hanya untuk tujuan keamanan dan audit keamanan yang sah. Jangan gunakan untuk aktivitas ilegal atau merugikan orang lain.**

## Dork Google Dorking

### 1. Pencarian Dasar API Key
```
"OPENAI_API_KEY" "sk-"
"openai_api_key" "sk-"
"OPENAI-API-KEY" "sk-"
```

### 2. Pencarian dengan Variasi Format
```
"OPENAI_API_KEY=" "sk-"
"openai_api_key=" "sk-"
"OPENAI-API-KEY=" "sk-"
"OPENAI_API_KEY: " "sk-"
"openai_api_key: " "sk-"
```

### 3. Pencarian di File Konfigurasi
```
filetype:env "OPENAI_API_KEY" "sk-"
filetype:json "OPENAI_API_KEY" "sk-"
filetype:yaml "OPENAI_API_KEY" "sk-"
filetype:yml "OPENAI_API_KEY" "sk-"
filetype:toml "OPENAI_API_KEY" "sk-"
filetype:ini "OPENAI_API_KEY" "sk-"
filetype:txt "OPENAI_API_KEY" "sk-"
filetype:log "OPENAI_API_KEY" "sk-"
```

### 4. Pencarian di Repository Code
```
site:github.com "OPENAI_API_KEY" "sk-"
site:gitlab.com "OPENAI_API_KEY" "sk-"
site:bitbucket.org "OPENAI_API_KEY" "sk-"
site:gitee.com "OPENAI_API_KEY" "sk-"
```

### 5. Pencarian di Pastebin dan Situs Serupa
```
site:pastebin.com "OPENAI_API_KEY" "sk-"
site:hastebin.com "OPENAI_API_KEY" "sk-"
site:dpaste.com "OPENAI_API_KEY" "sk-"
site:justpaste.it "OPENAI_API_KEY" "sk-"
site:paste.ee "OPENAI_API_KEY" "sk-"
```

### 6. Pencarian dengan Pattern Spesifik
```
"OPENAI_API_KEY" "sk-proj-"
"OPENAI_API_KEY" "sk-or-"
"OPENAI_API_KEY" "sk-"
"openai" "sk-" "api" "key"
```

### 7. Pencarian di Dokumentasi dan Tutorial
```
"OPENAI_API_KEY" "sk-" tutorial
"OPENAI_API_KEY" "sk-" example
"OPENAI_API_KEY" "sk-" demo
"OPENAI_API_KEY" "sk-" sample
```

### 8. Pencarian dengan Exclude Pattern
```
"OPENAI_API_KEY" "sk-" -"your-api-key-here"
"OPENAI_API_KEY" "sk-" -"replace-with-your-key"
"OPENAI_API_KEY" "sk-" -"YOUR_API_KEY"
```

## Dork Shodan

### 1. Pencarian di Shodan
```
"OPENAI_API_KEY" "sk-"
"openai_api_key" "sk-"
"OPENAI-API-KEY" "sk-"
```

### 2. Pencarian dengan Port Spesifik
```
"OPENAI_API_KEY" "sk-" port:80
"OPENAI_API_KEY" "sk-" port:443
"OPENAI_API_KEY" "sk-" port:8080
"OPENAI_API_KEY" "sk-" port:3000
```

## Dork GitHub Advanced Search

### 1. Pencarian di GitHub
```
"OPENAI_API_KEY" "sk-" language:python
"OPENAI_API_KEY" "sk-" language:javascript
"OPENAI_API_KEY" "sk-" language:typescript
"OPENAI_API_KEY" "sk-" language:java
"OPENAI_API_KEY" "sk-" language:go
```

### 2. Pencarian dengan Path Spesifik
```
"OPENAI_API_KEY" "sk-" path:.env
"OPENAI_API_KEY" "sk-" path:config
"OPENAI_API_KEY" "sk-" path:secrets
"OPENAI_API_KEY" "sk-" path:credentials
```

## Dork BinaryEdge

### 1. Pencarian di BinaryEdge
```
"OPENAI_API_KEY" "sk-"
"openai_api_key" "sk-"
"OPENAI-API-KEY" "sk-"
```

## Dork Censys

### 1. Pencarian di Censys
```
"OPENAI_API_KEY" "sk-"
"openai_api_key" "sk-"
"OPENAI-API-KEY" "sk-"
```

## Tips Pencarian Lanjutan

### 1. Kombinasi dengan Operator Boolean
```
("OPENAI_API_KEY" OR "openai_api_key") AND "sk-" AND NOT "example"
("OPENAI_API_KEY" OR "openai_api_key") AND "sk-" AND NOT "placeholder"
```

### 2. Pencarian dengan Regex Pattern
```
"OPENAI_API_KEY" "sk-[a-zA-Z0-9]{20,}"
"openai_api_key" "sk-[a-zA-Z0-9]{20,}"
```

### 3. Pencarian dengan Wildcard
```
"OPENAI_API_KEY" "sk-*"
"openai_api_key" "sk-*"
```

## Tools Tambahan

### 1. GitLeaks
```bash
gitleaks detect --source . --verbose
```

### 2. TruffleHog
```bash
trufflehog filesystem /path/to/directory
```

### 3. GitGuardian
```bash
ggshield scan path /path/to/directory
```

## Etika dan Keamanan

### ✅ Yang Boleh Dilakukan:
- Audit keamanan aplikasi sendiri
- Penelitian keamanan yang sah
- Melaporkan vulnerability ke pemilik yang sah
- Edukasi keamanan

### ❌ Yang Tidak Boleh Dilakukan:
- Menggunakan API key yang ditemukan untuk keperluan pribadi
- Menyebarkan API key yang ditemukan
- Mengakses sistem tanpa izin
- Aktivitas ilegal lainnya

## Cara Melaporkan Kebocoran

1. **Identifikasi pemilik yang sah** dari API key yang bocor
2. **Hubungi pemilik** melalui saluran resmi
3. **Laporkan ke platform** (GitHub, GitLab, dll)
4. **Dokumentasikan** temuan untuk referensi

## Referensi

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Google Dorking Guide](https://www.exploit-db.com/google-hacking-database)
- [Shodan Search Engine](https://www.shodan.io/)
- [GitHub Security](https://github.com/security)
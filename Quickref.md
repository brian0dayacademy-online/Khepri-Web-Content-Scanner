# Khepri Quick Reference

## Installation
```bash
bash setup.sh
```

## Basic Commands

### Simple Scan
```bash
python3 khepri.py -u http://target.com -w wordlist.txt
```

### With Extensions
```bash
python3 khepri.py -u http://target.com -w wordlist.txt -x php,html,js
```

### Fast Scan (More Threads)
```bash
python3 khepri.py -u http://target.com -w wordlist.txt -t 50
```

### Save Results
```bash
python3 khepri.py -u http://target.com -w wordlist.txt -o results.txt
```

## Common Options

| Flag | Description | Example |
|------|-------------|---------|
| `-u` | Target URL | `-u http://example.com` |
| `-w` | Wordlist path | `-w /path/to/wordlist.txt` |
| `-t` | Threads | `-t 20` |
| `-x` | Extensions | `-x php,asp,html` |
| `-o` | Output file | `-o results.txt` |
| `--timeout` | Request timeout | `--timeout 15` |
| `--status-codes` | Codes to show | `--status-codes 200,403` |
| `--follow-redirects` | Follow redirects | `--follow-redirects` |

## Status Code Colors

- 🟢 **200** (OK) - Green
- 🟡 **301/302/307** (Redirect) - Yellow  
- 🔴 **401/403** (Unauthorized/Forbidden) - Red

## Content Categories

Khepri automatically categorizes findings:

- 📁 **Directories** - Any path ending with /
- 🖼️ **Images** - jpg, png, gif, svg, ico, webp, etc.
- 🎥 **Videos** - mp4, avi, mov, webm, mkv, etc.
- 🔊 **Audio** - mp3, wav, flac, ogg, m4a, etc.
- 📄 **Documents** - pdf, docx, xlsx, pptx, txt, etc.
- 📦 **Archives** - zip, tar, gz, rar, 7z, etc.
- 💻 **Code Files** - py, js, php, html, css, etc.
- 📋 **Other Files** - Everything else

## Performance Tips

1. **Start Conservative:** 10-20 threads initially
2. **Increase Gradually:** Monitor for rate limiting
3. **Adjust Timeout:** Increase for slow targets
4. **Use Specific Extensions:** Only test what you need
5. **Good Wordlists:** Use targeted lists for better results

## Example Workflows

### Web Application Scan
```bash
python3 khepri.py -u http://webapp.com -w common.txt -x php,asp,aspx,jsp -t 20
```

### Media Server Scan
```bash
python3 khepri.py -u http://media.com -w directories.txt -x mp4,mp3,jpg,png
```

### API Enumeration
```bash
python3 khepri.py -u http://api.example.com -w api-endpoints.txt -x json,xml
```

### Quick Test Scan
```bash
python3 khepri.py -u http://target.com -w sample-wordlist.txt -t 5
```

## Recommended Wordlists

- **SecLists** - https://github.com/danielmiessler/SecLists
  - `Discovery/Web-Content/common.txt` (4k entries)
  - `Discovery/Web-Content/big.txt` (20k entries)
  - `Discovery/Web-Content/directory-list-2.3-medium.txt` (220k entries)

- **Dirbuster** - Built into Kali Linux
  - `/usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt`

## Troubleshooting

| Issue | Solution |
|-------|----------|
| No results | Try different wordlist or extensions |
| Connection errors | Check URL, firewall, increase timeout |
| Rate limited | Reduce threads (-t 5) |
| Slow scan | Increase threads or reduce timeout |

## Legal & Ethical Use

⚠️ Only use on authorized targets:
- Your own systems
- Systems with written permission
- Authorized bug bounty programs

Unauthorized access is illegal!
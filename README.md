# Khepri 🪲

```
 ____  __.__                        .__ 
|    |/ _|  |__   ____ _____________|__|
|      < |  |  \_/ __ \____ \_  __ \  |
|    |  \|   Y  \  ___/|  |_> >  | \/  |
|____|__ \___|  /\___  >   __/|__|  |__|
        \/    \/     \/|__|             
```

**Khepri** is an advanced directory and file enumeration tool that goes beyond traditional tools like gobuster by automatically categorizing discovered content into meaningful groups (images, videos, audio, documents, etc.).

## Features

- 🚀 **Fast Async Enumeration** - Concurrent request handling with configurable threads
- 📁 **Smart Categorization** - Automatically categorizes files by type:
  - Directories
  - Images (jpg, png, gif, svg, etc.)
  - Videos (mp4, avi, mov, etc.)
  - Audio (mp3, wav, flac, etc.)
  - Documents (pdf, docx, xlsx, etc.)
  - Archives (zip, tar, rar, etc.)
  - Code files (py, js, php, etc.)
  - Other files
- 🎨 **Rich Output** - Beautiful terminal output with colors and progress bars
- 🔧 **Flexible Configuration** - Custom extensions, status codes, timeouts, and more
- 📊 **Detailed Statistics** - Track requests/sec, success rate, and categorized results

## Installation

1. **Clone or download the files:**
```bash
# Files needed:
# - khepri.py (main script)
# - sample-wordlist.txt (or your own wordlist)
```

2. **Install dependencies:**
```bash
pip install aiohttp rich --break-system-packages
```

3. **Make executable:**
```bash
chmod +x khepri.py
```

## Usage

### Basic Usage

```bash
python3 khepri.py -u http://example.com -w sample-wordlist.txt
```

### Advanced Usage

```bash
# With custom extensions
python3 khepri.py -u http://example.com -w wordlist.txt -x php,html,js,txt

# With more threads for faster scanning
python3 khepri.py -u http://example.com -w wordlist.txt -t 50

# Custom status codes to display
python3 khepri.py -u http://example.com -w wordlist.txt --status-codes 200,301,403

# Follow redirects
python3 khepri.py -u http://example.com -w wordlist.txt --follow-redirects

# Custom User-Agent
python3 khepri.py -u http://example.com -w wordlist.txt --user-agent "Mozilla/5.0"

# Complete example with all options
python3 khepri.py -u http://example.com -w wordlist.txt \
  -t 20 \
  -x php,html,js,asp,aspx \
  --timeout 15 \
  --status-codes 200,204,301,302,401,403 \
  --follow-redirects
```

## Command-Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `-u, --url` | Target URL (required) | - |
| `-w, --wordlist` | Path to wordlist file (required) | - |
| `-t, --threads` | Number of concurrent threads | 10 |
| `-x, --extensions` | File extensions to check (comma-separated) | None |
| `--timeout` | Request timeout in seconds | 10 |
| `--user-agent` | Custom User-Agent string | Khepri/1.0 |
| `--status-codes` | Status codes to display (comma-separated) | 200,204,301,302,307,401,403 |
| `--follow-redirects` | Follow HTTP redirects | False |
| `-o, --output` | Save results to file | None |

## Output Example

```
════════════════════════════════════════
         Configuration
────────────────────────────────────────
Target URL:     http://example.com
Wordlist:       wordlist.txt
Threads:        10
Extensions:     php, html, js
Timeout:        10s
════════════════════════════════════════

Starting enumeration with 1500 requests...

200 http://example.com/admin/ [10.5KB]
403 http://example.com/backup/ [4.2KB]
200 http://example.com/images/ [8.1KB]
200 http://example.com/logo.png [45.3KB]
301 http://example.com/api/ [0B]

════════════════════════════════════════
         Enumeration Complete!
────────────────────────────────────────
Total Requests:  1,500
Found:          42
Time Elapsed:   15.3s
Requests/sec:   98.04
════════════════════════════════════════

═══ Discovered Content by Category ═══

┌─ Directories (5)
│ /admin/
│ /api/
│ /backup/
│ /images/
│ /uploads/

┌─ Images (12)
│ /logo.png
│ /banner.jpg
│ /images/header.png
...

┌─ Documents (3)
│ /readme.pdf
│ /manual.docx
│ /terms.pdf
```

## Wordlists

Khepri works with any line-separated wordlist. You can use:

- **Included:** `sample-wordlist.txt` - Basic wordlist for testing
- **SecLists:** [github.com/danielmiessler/SecLists](https://github.com/danielmiessler/SecLists)
- **Dirbuster Wordlists:** Included with Kali Linux
- **Custom:** Create your own based on target reconnaissance

## Tips & Best Practices

1. **Start Conservative:** Begin with 10-20 threads and increase if the target can handle it
2. **Use Extensions Wisely:** Only specify extensions relevant to your target (e.g., `-x php,asp` for web apps)
3. **Monitor Status Codes:** 403 (Forbidden) might indicate protected but existing resources
4. **Respect Rate Limits:** Adjust threads and timeout if you're getting blocked
5. **Custom Wordlists:** Tailor wordlists to your target (CMS-specific, technology-specific, etc.)

## Comparison with Gobuster

| Feature | Khepri | Gobuster |
|---------|--------|----------|
| Directory Enum | ✅ | ✅ |
| File Enum | ✅ | ✅ |
| Content Categorization | ✅ | ❌ |
| Rich Terminal UI | ✅ | ❌ |
| Async Performance | ✅ | ✅ |
| Extension Support | ✅ | ✅ |

## Security & Legal Notice

⚠️ **IMPORTANT:** This tool is for authorized security testing only. Only use Khepri on:
- Systems you own
- Systems you have explicit written permission to test
- Bug bounty programs where you're authorized

Unauthorized access to computer systems is illegal. The developers assume no liability for misuse.

## Troubleshooting

**Connection errors:**
- Check if target URL is accessible
- Verify firewall/proxy settings
- Increase timeout with `--timeout 20`

**Too many threads:**
- Reduce with `-t 5` if target is rate-limiting
- Some servers block aggressive scanning

**No results found:**
- Verify wordlist path is correct
- Try different extensions with `-x`
- Check if target requires authentication

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve wordlists

## License

MIT License - See LICENSE file for details

## Credits

Inspired by gobuster, dirb, and other enumeration tools.
Built with Python, aiohttp, and rich.

---

**Happy Hunting! 🪲**
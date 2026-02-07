# Khepri Output Example

When you run Khepri, you'll see output like this:

```
 ____  __.__                        .__ 
|    |/ _|  |__   ____ _____________|__|
|      < |  |  \_/ __ \____ \_  __ \  |
|    |  \|   Y  \  ___/|  |_> >  | \/  |
|____|__ \___|  /\___  >   __/|__|  |__|
        \/    \/     \/|__|             

Advanced Directory & File Enumeration Tool
Version 1.0 | By Your Name

╭────────────── Configuration ──────────────╮
│ Target URL:     http://example.com       │
│ Wordlist:       sample-wordlist.txt      │
│ Threads:        10                        │
│ Extensions:     php, html, js            │
│ Timeout:        10s                       │
╰───────────────────────────────────────────╯

Starting enumeration with 150 requests...

⠋ Scanning... ━━━━━━━━━━━━━━━━━━━━━━━━━━ 100/150 67%

200 http://example.com/admin/ [10.5KB]
403 http://example.com/backup/ [4.2KB]
200 http://example.com/images/ [8.1KB]
200 http://example.com/logo.png [45.3KB]
301 http://example.com/api/ [0B]
200 http://example.com/index.php [12.8KB]
200 http://example.com/styles.css [3.4KB]
200 http://example.com/video.mp4 [2.1MB]
200 http://example.com/song.mp3 [4.5MB]

╭─────── Enumeration Complete! ───────╮
│                                     │
╰─────────────────────────────────────╯

╭───────── Statistics ─────────╮
│ Total Requests:  150         │
│ Found:          42           │
│ Time Elapsed:   15.3s        │
│ Requests/sec:   9.80         │
╰──────────────────────────────╯

═══ Discovered Content by Category ═══

┌─ Directories (5)
│ /admin/
│ /api/
│ /backup/
│ /images/
│ /uploads/

┌─ Images (12)
│ /banner.jpg
│ /favicon.ico
│ /header.png
│ /images/photo1.jpg
│ /images/photo2.jpg
│ /logo.png
│ /profile.jpg

┌─ Videos (2)
│ /demo.mp4
│ /video.mp4

┌─ Audio (1)
│ /song.mp3

┌─ Documents (3)
│ /manual.pdf
│ /readme.pdf
│ /terms.pdf

┌─ Code Files (8)
│ /admin.php
│ /index.php
│ /login.php
│ /script.js
│ /styles.css

┌─ Other Files (11)
│ /.htaccess
│ /config.json
│ /data.xml
│ /robots.txt
│ /sitemap.xml

✓ Results saved to: results.txt
```

## Color Scheme

- **Cyan/Blue** - Directories and general info
- **Green** - Successful finds (200 status)
- **Yellow** - Redirects (301, 302, 307)
- **Red** - Forbidden/Unauthorized (401, 403)
- **Magenta** - Videos
- **Bright Blue** - Code files

## What Makes This Different from Gobuster?

1. **Automatic Categorization** - Instantly see what types of files were found
2. **Rich Terminal UI** - Beautiful, informative output with progress bars
3. **Multiple Enumerations** - Both directories AND files with extensions
4. **Organized Results** - Easy to identify valuable targets by category
5. **Visual Feedback** - Color-coded status codes and file types
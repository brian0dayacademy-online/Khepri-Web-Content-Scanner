#!/usr/bin/env python3
"""
Khepri - Advanced Directory and File Enumeration Tool
Similar to gobuster but with content categorization
"""

import argparse
import asyncio
import aiohttp
import sys
from pathlib import Path
from typing import List, Set, Dict
from urllib.parse import urljoin, urlparse
from collections import defaultdict
import time

from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
from rich.panel import Panel
from rich.text import Text
from rich import box

console = Console()

ASCII_ART = r"""
 ____  __.__                        .__ 
|    |/ _|  |__   ____ _____________|__|
|      < |  |  \_/ __ \____ \_  __ \  |
|    |  \|   Y  \  ___/|  |_> >  | \/  |
|____|__ \___|  /\___  >   __/|__|  |__|
        \/    \/     \/|__|             
"""

# Content type categories
IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.ico', '.webp', '.tiff'}
VIDEO_EXTENSIONS = {'.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm', '.mkv', '.m4v'}
AUDIO_EXTENSIONS = {'.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a'}
DOCUMENT_EXTENSIONS = {'.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx'}
ARCHIVE_EXTENSIONS = {'.zip', '.tar', '.gz', '.rar', '.7z', '.bz2', '.xz'}
CODE_EXTENSIONS = {'.py', '.js', '.html', '.css', '.php', '.java', '.cpp', '.c', '.rb', '.go', '.rs'}


class ContentCategory:
    """Categorizes discovered content"""
    
    def __init__(self):
        self.directories = set()
        self.images = set()
        self.videos = set()
        self.audio = set()
        self.documents = set()
        self.archives = set()
        self.code = set()
        self.other_files = set()
    
    def categorize(self, path: str, is_directory: bool = False):
        """Categorize a discovered path"""
        if is_directory:
            self.directories.add(path)
            return
        
        extension = Path(path).suffix.lower()
        
        if extension in IMAGE_EXTENSIONS:
            self.images.add(path)
        elif extension in VIDEO_EXTENSIONS:
            self.videos.add(path)
        elif extension in AUDIO_EXTENSIONS:
            self.audio.add(path)
        elif extension in DOCUMENT_EXTENSIONS:
            self.documents.add(path)
        elif extension in ARCHIVE_EXTENSIONS:
            self.archives.add(path)
        elif extension in CODE_EXTENSIONS:
            self.code.add(path)
        else:
            self.other_files.add(path)


class Khepri:
    """Main enumeration engine"""
    
    def __init__(self, url: str, wordlist: str, threads: int = 10, 
                 timeout: int = 10, user_agent: str = None,
                 status_codes: List[int] = None, extensions: List[str] = None,
                 follow_redirects: bool = False):
        self.base_url = url.rstrip('/')
        self.wordlist = wordlist
        self.threads = threads
        self.timeout = timeout
        self.user_agent = user_agent or "Khepri/1.0"
        self.status_codes = status_codes or [200, 204, 301, 302, 307, 401, 403]
        self.extensions = extensions or []
        self.follow_redirects = follow_redirects
        
        self.categories = ContentCategory()
        self.found_count = 0
        self.total_requests = 0
        self.start_time = None
        
    async def test_url(self, session: aiohttp.ClientSession, url: str, 
                       progress: Progress, task_id) -> Dict:
        """Test a single URL"""
        try:
            async with session.get(
                url, 
                timeout=aiohttp.ClientTimeout(total=self.timeout),
                allow_redirects=self.follow_redirects
            ) as response:
                self.total_requests += 1
                progress.update(task_id, advance=1)
                
                if response.status in self.status_codes:
                    return {
                        'url': url,
                        'status': response.status,
                        'size': response.content_length or 0,
                        'found': True
                    }
        except asyncio.TimeoutError:
            progress.update(task_id, advance=1)
            return {'found': False, 'error': 'timeout'}
        except Exception as e:
            progress.update(task_id, advance=1)
            return {'found': False, 'error': str(e)}
        
        return {'found': False}
    
    def load_wordlist(self) -> List[str]:
        """Load wordlist from file"""
        try:
            with open(self.wordlist, 'r', encoding='utf-8', errors='ignore') as f:
                words = [line.strip() for line in f if line.strip()]
            return words
        except FileNotFoundError:
            console.print(f"[bold red]Error:[/bold red] Wordlist file '{self.wordlist}' not found!")
            sys.exit(1)
    
    def generate_urls(self, words: List[str]) -> List[str]:
        """Generate URLs to test"""
        urls = []
        
        for word in words:
            # Test directory
            urls.append(urljoin(self.base_url, word + '/'))
            
            # Test file without extension
            urls.append(urljoin(self.base_url, word))
            
            # Test file with extensions
            for ext in self.extensions:
                if not ext.startswith('.'):
                    ext = '.' + ext
                urls.append(urljoin(self.base_url, word + ext))
        
        return urls
    
    async def enumerate(self):
        """Main enumeration logic"""
        self.start_time = time.time()
        
        # Load wordlist
        words = self.load_wordlist()
        urls = self.generate_urls(words)
        
        console.print(f"\n[cyan]Starting enumeration with {len(urls)} requests...[/cyan]\n")
        
        # Create session with custom headers
        headers = {'User-Agent': self.user_agent}
        connector = aiohttp.TCPConnector(limit=self.threads)
        
        async with aiohttp.ClientSession(headers=headers, connector=connector) as session:
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                BarColumn(),
                TaskProgressColumn(),
                console=console
            ) as progress:
                task = progress.add_task("[cyan]Scanning...", total=len(urls))
                
                # Create tasks
                tasks = [self.test_url(session, url, progress, task) for url in urls]
                
                # Process in batches
                batch_size = self.threads * 10
                for i in range(0, len(tasks), batch_size):
                    batch = tasks[i:i + batch_size]
                    results = await asyncio.gather(*batch)
                    
                    # Process results
                    for result in results:
                        if result.get('found'):
                            self.found_count += 1
                            url = result['url']
                            status = result['status']
                            size = result.get('size', 0)
                            
                            # Determine if directory or file
                            is_directory = url.endswith('/')
                            
                            # Categorize
                            path = urlparse(url).path
                            self.categories.categorize(path, is_directory)
                            
                            # Print finding
                            status_color = self._get_status_color(status)
                            size_str = self._format_size(size)
                            console.print(
                                f"[{status_color}]{status}[/{status_color}] "
                                f"[green]{url}[/green] [{size_str}]"
                            )
    
    def _get_status_color(self, status: int) -> str:
        """Get color for status code"""
        if status == 200:
            return "bold green"
        elif status in [301, 302, 307]:
            return "bold yellow"
        elif status in [401, 403]:
            return "bold red"
        else:
            return "white"
    
    def _format_size(self, size: int) -> str:
        """Format size in human readable format"""
        if size == 0:
            return "dim"
        
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024.0:
                return f"cyan{size:.1f}{unit}"
            size /= 1024.0
        return f"cyan{size:.1f}TB"
    
    def print_summary(self, output_file: str = None):
        """Print categorized summary"""
        elapsed = time.time() - self.start_time
        
        console.print("\n")
        console.print(Panel.fit(
            "[bold green]Enumeration Complete![/bold green]",
            border_style="green"
        ))
        
        # Statistics
        stats_table = Table(show_header=False, box=box.SIMPLE)
        stats_table.add_column(style="cyan")
        stats_table.add_column(style="white")
        
        stats_table.add_row("Total Requests:", f"{self.total_requests:,}")
        stats_table.add_row("Found:", f"{self.found_count:,}")
        stats_table.add_row("Time Elapsed:", f"{elapsed:.2f}s")
        stats_table.add_row("Requests/sec:", f"{self.total_requests/elapsed:.2f}")
        
        console.print(Panel(stats_table, title="[bold]Statistics[/bold]", border_style="blue"))
        
        # Categories
        console.print("\n[bold cyan]═══ Discovered Content by Category ═══[/bold cyan]\n")
        
        categories = [
            ("Directories", self.categories.directories, "blue"),
            ("Images", self.categories.images, "yellow"),
            ("Videos", self.categories.videos, "magenta"),
            ("Audio", self.categories.audio, "cyan"),
            ("Documents", self.categories.documents, "green"),
            ("Archives", self.categories.archives, "red"),
            ("Code Files", self.categories.code, "bright_blue"),
            ("Other Files", self.categories.other_files, "white")
        ]
        
        for category_name, items, color in categories:
            if items:
                console.print(f"\n[bold {color}]┌─ {category_name} ({len(items)})[/bold {color}]")
                for item in sorted(items):
                    console.print(f"[{color}]│[/{color}] {item}")
        
        # Save to file if requested
        if output_file:
            self.save_results(output_file, elapsed, categories)
    
    def save_results(self, output_file: str, elapsed: float, categories: List):
        """Save results to file"""
        try:
            with open(output_file, 'w') as f:
                f.write("="*60 + "\n")
                f.write("KHEPRI ENUMERATION RESULTS\n")
                f.write("="*60 + "\n\n")
                
                f.write(f"Target: {self.base_url}\n")
                f.write(f"Total Requests: {self.total_requests:,}\n")
                f.write(f"Found: {self.found_count:,}\n")
                f.write(f"Time Elapsed: {elapsed:.2f}s\n")
                f.write(f"Requests/sec: {self.total_requests/elapsed:.2f}\n\n")
                
                f.write("="*60 + "\n")
                f.write("DISCOVERED CONTENT BY CATEGORY\n")
                f.write("="*60 + "\n\n")
                
                for category_name, items, _ in categories:
                    if items:
                        f.write(f"\n{category_name} ({len(items)}):\n")
                        f.write("-" * 40 + "\n")
                        for item in sorted(items):
                            f.write(f"  {item}\n")
                
                f.write("\n" + "="*60 + "\n")
            
            console.print(f"\n[bold green]✓[/bold green] Results saved to: [cyan]{output_file}[/cyan]")
        except Exception as e:
            console.print(f"\n[bold red]Error saving results:[/bold red] {e}")


def print_banner():
    """Print Khepri banner"""
    console.print(f"[bold cyan]{ASCII_ART}[/bold cyan]")
    console.print("[bold white]Advanced Directory & File Enumeration Tool[/bold white]")
    console.print("[dim]Version 1.0 | By Your Name[/dim]\n")


def main():
    parser = argparse.ArgumentParser(
        description="Khepri - Advanced Directory and File Enumeration Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument('-u', '--url', required=True, help='Target URL')
    parser.add_argument('-w', '--wordlist', required=True, help='Path to wordlist file')
    parser.add_argument('-t', '--threads', type=int, default=10, help='Number of concurrent threads (default: 10)')
    parser.add_argument('-x', '--extensions', help='File extensions to check (comma-separated, e.g., php,html,js)')
    parser.add_argument('--timeout', type=int, default=10, help='Request timeout in seconds (default: 10)')
    parser.add_argument('--user-agent', help='Custom User-Agent string')
    parser.add_argument('--status-codes', help='Status codes to display (comma-separated, default: 200,204,301,302,307,401,403)')
    parser.add_argument('--follow-redirects', action='store_true', help='Follow redirects')
    parser.add_argument('-o', '--output', help='Save results to file')
    
    args = parser.parse_args()
    
    # Parse extensions
    extensions = []
    if args.extensions:
        extensions = [ext.strip() for ext in args.extensions.split(',')]
    
    # Parse status codes
    status_codes = None
    if args.status_codes:
        status_codes = [int(code.strip()) for code in args.status_codes.split(',')]
    
    # Print banner
    print_banner()
    
    # Display configuration
    config_table = Table(show_header=False, box=box.ROUNDED)
    config_table.add_column(style="cyan", width=20)
    config_table.add_column(style="white")
    
    config_table.add_row("Target URL:", args.url)
    config_table.add_row("Wordlist:", args.wordlist)
    config_table.add_row("Threads:", str(args.threads))
    config_table.add_row("Extensions:", ', '.join(extensions) if extensions else "None")
    config_table.add_row("Timeout:", f"{args.timeout}s")
    
    console.print(Panel(config_table, title="[bold]Configuration[/bold]", border_style="green"))
    
    # Create and run scanner
    khepri = Khepri(
        url=args.url,
        wordlist=args.wordlist,
        threads=args.threads,
        timeout=args.timeout,
        user_agent=args.user_agent,
        status_codes=status_codes,
        extensions=extensions,
        follow_redirects=args.follow_redirects
    )
    
    try:
        asyncio.run(khepri.enumerate())
        khepri.print_summary(args.output)
    except KeyboardInterrupt:
        console.print("\n[bold red]Scan interrupted by user![/bold red]")
        khepri.print_summary(args.output)
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
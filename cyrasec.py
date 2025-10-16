# CYRASEC V3 - Hack Lab Edition (PERFECT CENTERED BANNER + FULL DIVIDER)

import os
import subprocess
import random
import time
from datetime import datetime
from rich.console import Console
from rich.status import Status
from rich.align import Align
from rich.text import Text
from shutil import get_terminal_size

def hacker_login():
    console.clear()
    hacklab_banner()
    print_full_divider()
    console.print("[bold cyan]🔐 ACCESS CONTROL PANEL – CYRASEC v3[/bold cyan]", justify="center")
    time.sleep(0.5)

    console.print("\n[bold green]Enter ID:[/bold green] ", end="")
    user_id = input().strip()

    from getpass import getpass
    console.print("[bold green]Enter Password:[/bold green] ", end="")
    password = getpass("").strip()


    if user_id != "Founder" or password != "Agh6689":
        console.print("\n[bold red]ACCESS DENIED.[/bold red] Intrusion attempt logged.", justify="center")
        time.sleep(1.2)
        console.print("[red]⚠️ Tracing IP... Notifying firewall...[/red]", justify="center")
        time.sleep(1.5)
        console.clear()
        exit()
    else:
        console.print("\n[bold green]ACCESS VERIFIED.[/bold green] Welcome back, Founder.", justify="center")
        time.sleep(1.2)
        console.clear()


console = Console()

def ascii_cyrasec():
    lines = [
        r"[red]           ) (            (              [/red]",
        r"[orange1]   (    ( /( )\ )   (     )\ )      (    [/orange1]",
        r"[yellow]   )\   )\()|()/(   )\   (()/((     )\   [/yellow]",
        r"[bright_yellow] (((_) ((_)\ /(_)|(((_)(  /(_))\  (((_)  [/bright_yellow]",
        r"[yellow] )\_____ ((_|_))  )\ _ )\(_))((_) )\___  [/yellow]",
        r"[orange1]((/ __\ \ / / _ \ (_)_\(_) __| __((/ __| [/orange1]",
        r"[red] | (__ \ V /|   /  / _ \ \__ \ _| | (__  [/red]",
        r"[orange1]  \___| |_| |_|_\ /_/ \_\|___/___| \___| [/orange1]",
    ]
    return lines

def hacklab_banner():
    banner = r"""
[bright_cyan]    _____     __   __      ____   _    _           _     
   / ____|    \ \ / /     / __ \ | |  | |   /\    | |    
  | |     ___  \ V /___  | |  | || |__| |  /  \   | |    
  | |    / _ \  > <| _ \ | |  | ||  __  | / /\ \  | |    
  | |___| (_) |/ . \ (_) || |__| || |  | |/ ____ \ | |____
   \_____\___//_/ \_\___/  \____/ |_|  |_/_/    \_\|______|
[/bright_cyan]
"""
    console.print(banner, justify="center")

def motd():
    quotes = [
        "\"The quieter you become, the more you can hear.\" — Ram Dass",
        "\"We are all apprentices in a craft where no one ever becomes a master.\" — Hemingway",
        "\"Security is not a product, but a process.\" — Bruce Schneier",
        "\"Hacking is not a crime. It's a survival trait.\"",
        "\"Every wall is a door.\" — Emerson",
        "\"Welcome to the CYRASEC underground lab.\""
    ]
    console.print(f"[bold yellow]MOTD:[/bold yellow] {random.choice(quotes)}", justify="center")
    time.sleep(1.4)

def fake_status():
    msgs = [
        "[green][OK][/green] Initializing Nuclei engine...",
        "[green][OK][/green] Loading CYRASEC templates...",
        "[green][OK][/green] Connecting to threat database...",
        "[red][FAIL][/red] Could not update threat signatures (offline mode)",
        "[green][OK][/green] Loading Dirsearch module...",
        "[green][OK][/green] Loading Wapiti core...",
        "[green][OK][/green] Preparing browser sandbox...",
        "[green][OK][/green] Starting CYRASEC Unified Lab...",
        "[green][OK][/green] Ready.",
    ]
    for i, msg in enumerate(msgs):
        console.print(msg)
        time.sleep(random.uniform(0.10, 0.23))
        # Add an empty line after the last message
        if i == len(msgs) - 1:
            console.print("")  # This adds a blank line!

def access_granted():
    for _ in range(2):
        console.print("[yellow]Accessing secure lab...[/yellow]", end="\r")
        time.sleep(0.17)
    # Move to a new line before ACCESS GRANTED
    print()  # Standard print to ensure a clean newline!
    console.print("[bold green]ACCESS GRANTED[/bold green]")
    time.sleep(0.7)
    console.clear()


def print_full_divider():
    width = get_terminal_size((80, 20)).columns
    line = "─" * width
    console.print(f"[bright_cyan]{line}[/bright_cyan]")

def startup_animation():
    console.clear()
    hacklab_banner()
    motd()
    fake_status()
    access_granted()
    banner_lines = ascii_cyrasec()
    for i in range(3, 0, -1):
        console.clear()
        console.print("\n[bold bright_white]WELCOME TO[/bold bright_white]\n", justify="center")
        for line in banner_lines:
            console.print(line, justify="center")
        console.print("\n[bold green]{}[/bold green]\n".format(i), justify="center")
        time.sleep(0.7)
    console.clear()

def exit_animation():
    banner_lines = ascii_cyrasec()
    for i in range(3, 0, -1):
        console.clear()
        console.print("\n\n[bold bright_magenta]GOODBYE GANESH[/bold bright_magenta]\n", justify="center")
        for line in banner_lines:
            console.print(line, justify="center")
        console.print("\n[bold red]EXITING IN {}[/bold red]\n".format(i), justify="center")
        time.sleep(0.7)
    time.sleep(0.5)
    console.clear()

def show_banner():
    # Print each line of the colored ASCII CYRASEC banner centered
    for line in ascii_cyrasec():
        console.print(line, justify="center")
    # Subtitle centered
    console.print("[bold red]🔥 THE Hacker’s Worst Nightmare 🔥[/bold red]", justify="center")
    print_full_divider()

def get_target_input():
    print_full_divider()
    console.print("[bright_cyan]>[/bright_cyan]", end="")
    target = input(" Enter target domain (e.g., example.com): ")
    if not target.strip():
        raise ValueError("Target domain cannot be empty.")
    return target.strip()

def create_output_folder(target):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    folder_name = f"{timestamp}_{target.replace('https://', '').replace('http://', '').replace('/', '')}"
    path = os.path.join("cyrasec-results", folder_name)
    os.makedirs(path, exist_ok=True)
    return path

def run_nuclei(target, output_path):
    try:
        with Status("[bold yellow]Loading... Scanning with Nuclei[/bold yellow]", spinner="dots") as status:
            time.sleep(0.8)
            with open(output_path, "a") as f:
                f.write("\n===== NUCLEI SCAN =====\n")
                subprocess.run([
                    r"C:\Users\ganes\Desktop\CYRASEC\nuclei\nuclei.exe",
                    "-u", target,
                    "-nc"  # ✅ Disable color output for clean report
                ], stdout=f, stderr=subprocess.STDOUT)
        console.print("[green]Nuclei scan completed.[/green]")
    except Exception as e:
        console.print(f"[red]Nuclei scan failed: {e}[/red]")

def run_dirsearch(target, output_path):
    try:
        with Status("[bold yellow]Loading... Scanning with Dirsearch[/bold yellow]", spinner="dots") as status:
            time.sleep(0.8)
            dirsearch_path = r"C:\Users\ganes\Desktop\CYRASEC\dirsearch\dirsearch-master\dirsearch.py"
            with open(output_path, "a") as f:
                f.write("\n===== DIRSEARCH =====\n")
                subprocess.run(["python", dirsearch_path, "-u", target, "-e", "php,html,js"], stdout=f, stderr=subprocess.STDOUT)
        console.print("[green]Dirsearch completed.[/green]")
    except Exception as e:
        console.print(f"[red]Dirsearch failed: {e}[/red]")

def run_wapiti(target, output_path):
    try:
        with Status("[bold yellow]Loading... Scanning with Wapiti[/bold yellow]", spinner="dots") as status:
            time.sleep(0.8)
            os.environ["PYTHONIOENCODING"] = "utf-8"
            with open(output_path, "a") as f:
                f.write("\n===== WAPITI =====\n")
                subprocess.run(["wapiti", "-u", target, "-f", "txt"], stdout=f, stderr=subprocess.STDOUT)
        console.print("[green]Wapiti scan completed.[/green]")
    except Exception as e:
        console.print(f"[red]Wapiti scan failed: {e}[/red]")

def capture_screenshot(target, output_folder):
    try:
        with Status("[bold yellow]Loading... Capturing Screenshot[/bold yellow]", spinner="dots") as status:
            time.sleep(0.8)
            from playwright.sync_api import sync_playwright # type: ignore
            def take_screenshot():
                with sync_playwright() as p:
                    browser = p.chromium.launch()
                    page = browser.new_page()
                    page.goto("https://" + target if not target.startswith("http") else target)
                    screenshot_path = os.path.join(output_folder, "screenshot.png")
                    page.screenshot(path=screenshot_path, full_page=True)
                    browser.close()
            take_screenshot()
        console.print("[green]Screenshot captured.[/green]")
    except Exception as e:
        console.print(f"[red]Screenshot failed: {e}[/red]")

def print_menu():
    print_full_divider()
    console.print("[bold bright_green]1.[/bold bright_green] Run Nuclei Scan", justify="center")
    console.print("[bold bright_green]2.[/bold bright_green] Run Dirsearch", justify="center")
    console.print("[bold bright_green]3.[/bold bright_green] Run Wapiti", justify="center")
    console.print("[bold bright_green]4.[/bold bright_green] Capture Screenshot (Playwright)", justify="center")
    console.print("[bold bright_green]5.[/bold bright_green] Run All Scans", justify="center")
    console.print("[bold bright_green]6.[/bold bright_green] Exit", justify="center")
    print_full_divider()

def main():
    hacker_login()
    startup_animation()
    show_banner()
    target = get_target_input()
    output_folder = create_output_folder(target)
    output_path = os.path.join(output_folder, "scan_output.txt")

    while True:
        print_menu()
        console.print("[bright_cyan]>[/bright_cyan]", end="")
        choice = input(" Enter your choice: ").strip()

        if choice == "1":
            run_nuclei(target, output_path)
        elif choice == "2":
            run_dirsearch(target, output_path)
        elif choice == "3":
            run_wapiti(target, output_path)
        elif choice == "4":
            capture_screenshot(target, output_folder)
        elif choice == "5":
            run_nuclei(target, output_path)
            run_dirsearch(target, output_path)
            run_wapiti(target, output_path)
            capture_screenshot(target, output_folder)
        elif choice == "6":
            exit_animation()
            break
        else:
            console.print("[red]Invalid choice. Please try again.[/red]")

if __name__ == "__main__":
    main()

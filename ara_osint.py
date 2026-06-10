import socket
import json

def banner():
    print("=" * 40)
    print("        ARA OSINT TOOL v1.0")
    print("=" * 40)

def check_domain(domain):
    print(f"\n[*] Scanning Domain: {domain}")
    try:
        ip = socket.gethostbyname(domain)
        print(f"[+] IP Address: {ip}")
    except Exception as e:
        print(f"[-] Could not resolve domain: {e}")

def check_username(username):
    print(f"\n[*] Checking Username: {username}")
    platforms = {
        "GitHub": f"https://github.com/{username}",
        "Instagram": f"https://instagram.com/{username}",
        "Twitter/X": f"https://x.com/{username}"
    }
    for platform, url in platforms.items():
        print(f"[+] {platform}: {url}")

if __name__ == "__main__":
    banner()
    check_domain("google.com")
    check_username("testuser")

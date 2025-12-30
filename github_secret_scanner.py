import requests
import re
import sys

GITHUB_API = "https://api.github.com/repos"

SECRET_PATTERNS = {
    "API Key": r"api[_-]?key\s*=\s*['\"][A-Za-z0-9_\-]{8,}['\"]",
    "Password": r"password\s*=\s*['\"].+['\"]",
    "AWS Key": r"AKIA[0-9A-Z]{16}",
    "Token": r"token\s*=\s*['\"][A-Za-z0-9_\-]{8,}['\"]",
    "Secret": r"secret\s*=\s*['\"].+['\"]"
}

def scan_content(content, file_path):
    findings = []
    for name, pattern in SECRET_PATTERNS.items():
        if re.search(pattern, content, re.IGNORECASE):
            findings.append(name)
    if findings:
        print(f"[!] Secrets trouvés dans {file_path} : {', '.join(findings)}")

def scan_repo(owner, repo):
    url = f"{GITHUB_API}/{owner}/{repo}/contents"
    response = requests.get(url)

    if response.status_code != 200:
        print("Erreur d'accès au repo")
        return

    files = response.json()

    for file in files:
        if file["type"] == "file":
            raw = requests.get(file["download_url"])
            if raw.status_code == 200:
                scan_content(raw.text, file["path"])

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python github_secret_scanner.py owner repo")
        sys.exit(1)

    owner = sys.argv[1]
    repo = sys.argv[2]
    scan_repo(owner, repo)

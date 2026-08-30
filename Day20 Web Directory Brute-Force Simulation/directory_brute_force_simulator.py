import requests


WORDLIST = [
    "admin",
    "dashboard",
    "api/v1",
    ".env",
    "backup.sql",
    "backup"
]

def audit_directory_paths(base_url,wordlist) :
    print(f"[*] Discovering Endpoints for : {base_url}")

    for directory in WORDLIST :
        target_path = f"{base_url}/{directory}"
        try:
            response = requests.get(target_path, timeout=5)

            if response.status_code == 200:
                print(f"[MATCH DETECTED] Route accessible: {target_path} (Status: 200)")

            elif response.status_code == 403:
                print(f"[RESTRICTED ROUTE] Forbidden resource mapped: {target_path} (Status: 403)")
            else:
                print(f"[INFO] {target_path} → Status: {response.status_code}")
                
        except requests.RequestException:
            pass


audit_directory_paths("http://127.0.0.1:5000", WORDLIST)

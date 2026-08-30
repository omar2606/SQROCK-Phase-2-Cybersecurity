import re
from urllib.parse import unquote

#different types of logs(safe/1=1/suspisous)
MOCK_ACCESS_LOGS = [
    '192.168.1.45 - "GET /profile?id=5 HTTP/1.1" 200',
    '10.0.4.12 - "POST /auth/login?user=admin%27%20OR%20%271%27%3D%271 HTTP/1.1" 401',
    '172.16.5.9 - "GET /search?q=UNION%20SELECT%20%2A%20FROM%20users HTTP/1.1" 500',
    '192.168.1.88 - "GET /products?id=1%27%20OR%20%271%27%3D%271 HTTP/1.1" 200',
    '10.10.2.15 - "GET /login?username=admin%27--%20 HTTP/1.1" 401',
    '172.16.8.21 - "GET /user?id=5%27%20OR%20%271%27%3D%271%27-- HTTP/1.1" 500',
    '192.168.1.50 - "GET /home HTTP/1.1" 200',
    '192.168.1.51 - "GET /products?id=12 HTTP/1.1" 200',
    '192.168.1.52 - "POST /auth/login HTTP/1.1" 200',
    '10.0.4.25 - "GET /api/user?id=7%27%20UNION%20SELECT%20username%2Cpassword%20FROM%20users-- HTTP/1.1" 500',
    '10.0.4.26 - "GET /search?q=%27%20OR%20@@version%20LIKE%20%27%25 HTTP/1.1" 500',
    '192.168.1.60 - "GET /does-not-exist HTTP/1.1" 404',
]


#SQLi patterns
SQLI_PATTERNS = [
    r"\bOR\s+\d+\s*=\s*\d+",r"\bOR\s+['\"]?\w+['\"]?\s*=\s*['\"]?\w+['\"]?",
    r"\bAND\s+\d+\s*=\s*\d+",r"\bUNION\s+(?:ALL\s+)?SELECT\b",r"--",r"/\*.*?\*/",r"#",
    r"\bSELECT\b.+\bFROM\b",r"\bINSERT\s+INTO\b",
    r"\bUPDATE\s+\w+\s+SET\b",r"\bDELETE\s+FROM\b",
    r"\bINFORMATION_SCHEMA\b",r"\bSYSOBJECTS\b",
    r"\bTABLE_NAME\b" ,r"\bCOLUMN_NAME\b",
    r"\bSLEEP\s*\(",r"\bBENCHMARK\s*\(",r"\bWAITFOR\s+DELAY\b",
    r"\b@@VERSION\b",r"\bEXTRACTVALUE\s*\(",r"\bUPDATEXML\s*\(",
    r"\bLIKE\s+['\"].*%",r"['\"]\s*(?:OR|AND|UNION|SELECT)\b",
]


def detect_sqli(log) :
    log = unquote(log) 
    for pattern in SQLI_PATTERNS :
        if re.search(pattern,log,re.IGNORECASE) :
            return True
    return False
if __name__ == "__main__":
    for log in MOCK_ACCESS_LOGS :
        if detect_sqli(log):
            print(f"[ALERT] Possible SQL Injection: {log}")
        else :
            print(f"[OK] {log}")


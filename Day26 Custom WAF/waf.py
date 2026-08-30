import re
import importlib.util
from pathlib import Path

#getting functions from day18
day18_file = (
    Path(__file__).parent.parent
    / "Day18-SQLi-Log-Detector"
    / "sqli_log_detection_engine.py"
)
spec = importlib.util.spec_from_file_location(
    "sqli_log_detection_engine",
    day18_file
)
sqli_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sqli_module)
detect_sqli = sqli_module.detect_sqli

#getting functions from day21
day21_file = (
    Path(__file__).parent.parent
    / "Day21 XSS Payload Sanitizer"
    / "xss_payload_sanitizer.py"
)
spec_xss = importlib.util.spec_from_file_location(
    "xss_payload_sanitizer",
    day21_file
)
xss_module = importlib.util.module_from_spec(spec_xss)
spec_xss.loader.exec_module(xss_module)

#test





class WAFMiddleware:

    def __init__(self):
        self.path_traversal_pattern = re.compile(r"(?i)\.\./")

    def inspect_payload(self, request_data):
        print(f"[*] Inspecting request: {request_data}")

        if detect_sqli(request_data):
            print("[WAF BLOCK] SQL Injection detected")
            return False

        sanitized_payload = xss_module.sanitize_user_input(request_data)
        if sanitized_payload != request_data:

            print("[WAF BLOCK] XSS payload detected")
            return False

        if self.path_traversal_pattern.search(request_data):
            print("[WAF BLOCK] Path Traversal detected")
            return False
        
        print("[WAF ALLOW] Payload is clean")
        return True

waf = WAFMiddleware()

TEST_REQUESTS = [
    "/home",
    "/search?q=hello",
    "/search?q=UNION SELECT password FROM users",
    "/comment?text=<script>alert(1)</script>",
    "/images/photo.jpg",
    "/images/../../etc/passwd",
]





print("\n" + "=" * 60)
print("CUSTOM WAF SECURITY TEST LOG")
print("=" * 60)

for request in TEST_REQUESTS:
    result = waf.inspect_payload(request)

    if result:
        print("[RESULT] ALLOWED")
    else:
        print("[RESULT] BLOCKED")

    print("-" * 60)
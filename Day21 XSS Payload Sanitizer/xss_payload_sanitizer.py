import html
import re

def sanitize_user_input(raw_payload):
    #removes any html special chars
    encoded = html.escape(raw_payload)

    #replace any SUS words with more safe version    
    stripped_output = re.sub(
        r"(?i)script|onerror|onload",
        "[PROHIBITED TOKEN]",
        encoded
    )
    
    return stripped_output


TEST_PAYLOADS = [
    "<script>alert(1)</script>",
    "<SCRIPT>alert(1)</SCRIPT>",
    "<img src=x onerror=alert(1)>",
    "<body onload=alert(1)>",
    "<script>document.cookie</script>",
    "<div onerror='alert(1)'>Test</div>",
    "<ScRiPt>alert(1)</ScRiPt>",
    "<img src='x' onerror='alert(document.domain)'>",
    "<script>fetch('/admin')</script>",
    "<svg onload=alert(1)>", 
    "awesome video, i wish i could make this"
]

if __name__ == "__main__":
    for payload in TEST_PAYLOADS:
        sanitized = sanitize_user_input(payload)

        print(f"Raw Input: {payload}")
        print(f"Neutralized: {sanitized}")

        if sanitized != payload:
            print("[PASS] Payload was modified/neutralized.")
        else:
            print("[FAIL] Payload was unchanged.")

        print("-" * 60)
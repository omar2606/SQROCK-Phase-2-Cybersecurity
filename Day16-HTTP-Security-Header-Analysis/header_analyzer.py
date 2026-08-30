import requests

def verify_headers(URL) :
    print(f"Audinting Target Headers of {URL}")

    try:
        response = requests.get(URL,timeout = 5)
        target_headers = ["Strict-Transport-Security", "Content-Security-Policy",
          "X-Frame-Options", "X-Content-Type-Options" ]

        for header in target_headers :
            if header in response.headers :
                print (f"Configured : {header} ->{response.headers[header][:40]}..")

            else :
                print(f"VULNERABLE: Missing Security Header -> {header}  ")   
        
    except Exception as e:
        print(f"[!] Target Unreachable: {e}")



verify_headers("http://127.0.0.1:8000")
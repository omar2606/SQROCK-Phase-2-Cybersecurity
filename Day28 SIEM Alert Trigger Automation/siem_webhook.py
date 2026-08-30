import requests
import json
from datetime import datetime

def send_alert_webhook(webhook_url, alert_data):
    
    headers = {
        "Content-Type": "application/json"
    }

    payload = {
    "text": f"🚨 CRITICAL SECURITY ALERT\n"
            f"Alert ID: {alert_data['alert_id']}\n"
            f"Type: {alert_data['type']}\n"
            f"Source: {alert_data['source']}\n"
            f"Severity: {alert_data['severity']}\n"
            f"Timestamp: {alert_data['timestamp']}"
    }


    print("\n" + "=" * 60)
    print("[*] SIEM ALERT DETECTED")
    print("=" * 60)


    print(f"[*] Dispatching webhook to {webhook_url[:28]}...")

    # Simulated execution
    print("[*] Simulated webhook request.")
    print("\n[ALERT PAYLOAD]")
    print(f"Alert ID   : {alert_data['alert_id']}")
    print(f"Type       : {alert_data['type']}")
    print(f"Source     : {alert_data['source']}")
    print(f"Severity   : {alert_data['severity']}")
    print(f"Timestamp  : {alert_data['timestamp']}")
    
    print("\n[*] Simulated webhook request.")
    print("[+] Webhook dispatched successfully.")
    print("=" * 60)

alert = {
    "alert_id": "SIEM-2026-001",
    "type": "Multiple Failed Logins",
    "source": "192.168.1.10",
    "severity": "CRITICAL",
    "timestamp": datetime.now().isoformat()
}

send_alert_webhook("https://hooks.slack.com/services/TEST/WEBHOOK",alert)


second_alert = {
    "alert_id": "SIEM-2026-002",
    "type": "SQL Injection Attempt",
    "source": "203.0.113.45",
    "severity": "HIGH",
    "timestamp": datetime.now().isoformat()
}

send_alert_webhook("https://hooks.slack.com/services/TEST/WEBHOOK",second_alert)
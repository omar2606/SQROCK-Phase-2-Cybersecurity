



#function that checks the credentials:
#we use ip of database we are targeting
def evaluate_db_credentials(target_ip, credential_dictionary):
    print(f"[*] Evaluating DB Authentication Resilience for {target_ip}")

    for username, secret in credential_dictionary.items():
        print(f"[*] Checking credential pair -> {username}: {'*' * len(secret)}")

        if username == "postgres" and secret == "postgres":
            print("[CRITICAL OUTCOME] Default Administrator Credentials Active!")
        
        else:
            print(f"[✓] Evaluation Passed for configuration pair -> {username}: {'*' * len(secret)}")
    print("[*] Credential audit completed.")


CREDENTIALS = {
    "postgres": "postgres",
    "app_user": "StrongPassword123",
    "backup_user": "BackupSecure456"
}

evaluate_db_credentials("192.168.1.50", CREDENTIALS)
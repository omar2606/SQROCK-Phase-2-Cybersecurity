
def analyze_dockerfile(path):
    print(f"[*] Parsing Dockerfile: {path}")

    with open(path, "r") as file:
        lines = file.readlines()
        for line in lines:
            if ":latest" in line: #checks for moving tags
                print("[WARNING] Unpinned image tag detected:", line.strip())

        if not any(line.strip().startswith("USER ") for line in lines):
            print("[WARNING] No USER instruction found — container may run as root.")

        for line in lines:
            if line.strip().upper() == "EXPOSE 22":
                print("[WARNING] SSH port 22 exposed.")


analyze_dockerfile("Dockerfile")
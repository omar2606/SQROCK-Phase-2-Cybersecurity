import subprocess
import sys
from pathlib import Path
from datetime import datetime


class AutomatedScanner:

    def __init__(self, target):
        self.target = target
        self.findings = []
        self.results = {}

        self.base_dir = Path(__file__).resolve().parent

    def run_script(self, script_path, name):
        print("\n" + "=" * 70)
        print(f"[*] Running {name}")
        print("=" * 70)

        try:
            result = subprocess.run(
                [sys.executable, str(script_path)],
                capture_output=True,
                text=True,
                timeout=60
            )

            output = result.stdout

            if result.stderr:
                output += "\n[STDERR]\n" + result.stderr

            self.results[name] = output

            print(output)

            if result.returncode == 0:
                print(f"[+] {name} completed successfully.")
            else:
                print(f"[-] {name} returned exit code {result.returncode}.")

        except subprocess.TimeoutExpired:
            self.results[name] = "ERROR: Script execution timed out."
            print(f"[-] {name} timed out.")

        except Exception as error:
            self.results[name] = f"ERROR: {error}"
            print(f"[-] Error running {name}: {error}")

    def run_recon(self):

        day17_folder = (
            self.base_dir.parent
            / "Day17-Local-Network-Port-Scanning"
        )

        day20_folder = (
            self.base_dir.parent
            / "Day20 Web Directory Brute-Force Simulator"
        )

        day17_scripts = list(day17_folder.glob("*.py"))
        day20_scripts = list(day20_folder.glob("*.py"))

        if day17_scripts:
            self.run_script(
                day17_scripts[0],
                "Day 17 - Local Port Scanner"
            )
        else:
            print("[-] Day 17 Python script not found.")

        if day20_scripts:
            self.run_script(
                day20_scripts[0],
                "Day 20 - Web Directory Scanner"
            )
        else:
            print("[-] Day 20 Python script not found.")

    def run_vulnerability_checks(self):

        day18 = (
            self.base_dir.parent
            / "Day18-SQLi-Log-Detector"
            / "sqli_log_detection_engine.py"
        )

        day21 = (
            self.base_dir.parent
            / "Day21 XSS Payload Sanitizer"
            / "xss_payload_sanitizer.py"
        )

        self.run_script(
            day18,
            "Day 18 - SQL Injection Detection"
        )

        self.run_script(
            day21,
            "Day 21 - XSS Payload Sanitization"
        )

    def generate_report(self):

        print("\n" + "=" * 70)
        print("[*] COMPILING FINAL SECURITY REPORT")
        print("=" * 70)

        timestamp = datetime.now().isoformat()

        report_path = self.base_dir / "final_security_report.txt"

        with open(report_path, "w", encoding="utf-8") as report:

            report.write("=" * 70 + "\n")
            report.write("SQROCK INTERNSHIP - FINAL SECURITY REPORT\n")
            report.write("DAY 30: AUTOMATED WEB VULNERABILITY SCANNER\n")
            report.write("=" * 70 + "\n\n")

            report.write(f"Target: {self.target}\n")
            report.write(f"Scan Time: {timestamp}\n\n")

            report.write("SCAN MODULES EXECUTED\n")
            report.write("-" * 70 + "\n")

            for module in self.results:
                report.write(f"[+] {module}\n")

            report.write("\n\nDETAILED SCAN OUTPUT\n")
            report.write("=" * 70 + "\n\n")

            for module, output in self.results.items():

                report.write(f"\n{'=' * 70}\n")
                report.write(f"{module}\n")
                report.write(f"{'=' * 70}\n")

                report.write(output)

                if not output.endswith("\n"):
                    report.write("\n")

            report.write("\n\nFINAL ASSESSMENT\n")
            report.write("=" * 70 + "\n")

            report.write(
                "The automated scanner successfully executed multiple "
                "security assessment modules covering reconnaissance, "
                "web endpoint discovery, SQL injection detection, and "
                "XSS payload analysis.\n"
            )

            report.write(
                "\nThe scanner is designed for authorized defensive "
                "security testing and vulnerability assessment.\n"
            )

        print(f"[+] Final report generated: {report_path}")

    def run(self):

        print("\n" + "#" * 70)
        print("      SQROCK INTERNSHIP FINAL SECURITY SCANNER")
        print("#" * 70)

        print(f"\n[*] Target: {self.target}")

        self.run_recon()

        self.run_vulnerability_checks()

        self.generate_report()

        print("\n" + "#" * 70)
        print("[-] SCAN COMPLETE")
        print("#" * 70)


if __name__ == "__main__":

    target = "http://127.0.0.1:5000"

    scanner = AutomatedScanner(target)

    scanner.run()
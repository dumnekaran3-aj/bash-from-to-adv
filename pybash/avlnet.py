
# by Defnder karan
import argparse
import subprocess
import shutil
import time
from datetime import datetime


def run(cmd):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return p.returncode, p.stdout.strip(), p.stderr.strip()
    except Exception as e:
        return 1, "", str(e)


def check_tools():
    return {
        "nmcli": shutil.which("nmcli"),
        "iw": shutil.which("iw"),
        "ip": shutil.which("ip")
    }


def get_interfaces():
    rc, out, _ = run(["iw", "dev"])
    interfaces = []

    if rc == 0:
        for line in out.splitlines():
            if line.strip().startswith("Interface"):
                interfaces.append(line.strip().split()[-1])

    return interfaces


def parse_line(line):
    fields = []
    current = ""
    escaped = False

    for char in line:
        if escaped:
            current += char
            escaped = False
        elif char == "\\":
            escaped = True
        elif char == ":":
            fields.append(current)
            current = ""
        else:
            current += char

    fields.append(current)
    return fields


def get_band(freq):
    try:
        f = int(freq)
        if 2400 <= f < 2500:
            return "2.4 GHz"
        elif 4900 <= f < 5925:
            return "5 GHz"
        elif 5925 <= f <= 7125:
            return "6 GHz"
    except ValueError:
        pass

    return "Unknown"


def scan_wifi():
    columns = "IN-USE,SSID,BSSID,CHAN,FREQ,RATE,SIGNAL,SECURITY"

    rc, output, error = run([
        "nmcli", "-t", "-e", "yes",
        "-f", columns,
        "dev", "wifi", "list",
        "--rescan", "yes"
    ])

    if rc != 0:
        print("Scan error:", error)
        return []

    networks = []

    for line in output.splitlines():
        data = parse_line(line)

        if len(data) < 8:
            continue

        active, ssid, bssid, channel, freq, rate, signal, security = data[:8]

        networks.append({
            "active": active == "*",
            "ssid": ssid or "<Hidden>",
            "bssid": bssid,
            "channel": channel,
            "frequency": freq,
            "band": get_band(freq),
            "rate": rate,
            "signal": signal,
            "security": security or "Unknown"
        })

    return networks


def display(networks):
    print("\n" + "=" * 65)
    print("              AV LNET WIFI SCANNER")
    print("=" * 65)
    print("Time:", datetime.now().astimezone().strftime("%H:%M:%S"))

    if not networks:
        print("\nNo Wi-Fi networks found.")
        return

    networks.sort(
        key=lambda x: int(x["signal"] or 0),
        reverse=True
    )

    for i, wifi in enumerate(networks, 1):
        status = "CONNECTED" if wifi["active"] else "VISIBLE"

        print(f"\n[{i}] {wifi['ssid']} [{status}]")
        print("-" * 45)
        print("BSSID       :", wifi["bssid"])
        print("Channel     :", wifi["channel"])
        print("Frequency   :", wifi["frequency"], "MHz")
        print("Band        :", wifi["band"])
        print("Signal      :", wifi["signal"], "%")
        print("Rate        :", wifi["rate"])
        print("Security    :", wifi["security"])

    print("\n" + "=" * 65)
    print("Total Networks :", len(networks))
    print("Connected APs  :", sum(x["active"] for x in networks))
    print("=" * 65)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-r", "--refresh", type=int, default=0)
    args = parser.parse_args()

    tools = check_tools()

    if not tools["nmcli"]:
        print("Install NetworkManager first:")
        print("sudo apt install network-manager iw")
        return

    print("Available tools:", tools)
    print("Interfaces:", get_interfaces())

    try:
        while True:
            networks = scan_wifi()
            display(networks)

            if args.refresh <= 0:
                break

            time.sleep(max(2, args.refresh))

    except KeyboardInterrupt:
        print("\nScanner stopped.")


if __name__ == "__main__":
    main()

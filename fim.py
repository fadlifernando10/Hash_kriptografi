import os
import json
import hashlib
import hmac
import argparse

BASELINE_FILE = "baseline.json"

def hash_file(filepath):
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def scan_folder(folder):
    result = {}
    for root, _, files in os.walk(folder):
        for file in files:
            path = os.path.join(root, file)
            result[path] = hash_file(path)
    return result

def generate_hmac(data_str, password):
    return hmac.new(password.encode(), data_str.encode(), hashlib.sha256).hexdigest()

def init(folder, password):
    print("[INIT] Memindai folder...")
    data = scan_folder(folder)

    data_str = json.dumps(data, sort_keys=True)
    mac = generate_hmac(data_str, password)

    baseline = {
        "data": data,
        "hmac": mac
    }

    with open(BASELINE_FILE, "w") as f:
        json.dump(baseline, f, indent=4)

    print(f"[INIT] Baseline disimpan: {BASELINE_FILE} (HMAC dilindungi)")

def check(folder, password):
    print("[CHECK] Memindai folder...")

    if not os.path.exists(BASELINE_FILE):
        print("[ERROR] Baseline tidak ditemukan!")
        return

    with open(BASELINE_FILE, "r") as f:
        baseline = json.load(f)

    data_old = baseline["data"]
    mac_old = baseline["hmac"]

    data_str = json.dumps(data_old, sort_keys=True)
    mac_check = generate_hmac(data_str, password)

    if not hmac.compare_digest(mac_old, mac_check):
        print("[ERROR] Baseline dimodifikasi! HMAC tidak valid — baseline tidak dipercaya.")
        return

    data_new = scan_folder(folder)

    unchanged = 0

    for path in data_old:
        if path not in data_new:
            print(f"[HAPUS] {path}")
        elif data_old[path] != data_new[path]:
            print(f"[UBAH] {path}")
            print(f" Baseline: {data_old[path][:16]}...")
            print(f" Sekarang: {data_new[path][:16]}...")
        else:
            unchanged += 1

    for path in data_new:
        if path not in data_old:
            print(f"[BARU] {path}")

    print(f"[OK] {unchanged} file tidak berubah")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["init", "check"])
    parser.add_argument("folder")
    parser.add_argument("--password", required=True)

    args = parser.parse_args()

    if args.command == "init":
        init(args.folder, args.password)
    elif args.command == "check":
        check(args.folder, args.password)

if __name__ == "__main__":
    main()

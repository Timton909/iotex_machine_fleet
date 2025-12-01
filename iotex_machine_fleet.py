import requests, time

def machine_fleet():
    print("IoTeX — Machine Fleet Activated (> 5000 devices registered in one tx)")
    seen = set()
    while True:
        r = requests.get("https://iotexscan.io/api/v2/transactions?limit=40")
        for tx in r.json().get("data", []):
            h = tx["hash"]
            if h in seen: continue
            seen.add(h)

            # IoTeX device registration via DID contract
            if tx.get("to") != "0x66b83677116c9e51837c9b9f9e4f1193d694c9e5": continue
            if "register" not in tx.get("input", "").lower(): continue

            # Count number of devices in calldata (rough)
            count = tx.get("input", "").count("0x000000000000000000000000")  # each device ID
            if count >= 5000:
                print(f"MACHINE FLEET ONLINE\n"
                      f"{count:,} IoT devices just registered in one tx\n"
                      f"Owner: {tx['from']}\n"
                      f"Tx: https://iotexscan.io/tx/{h}\n"
                      f"→ A real-world fleet just came online\n"
                      f"→ Robots, sensors, cars, drones — all on-chain now\n"
                      f"{'-'*70}")
        time.sleep(2.9)

if __name__ == "__main__":
    machine_fleet()

import hashlib
import time
import json

def create_sovereign_canary(secret_msg, target_delta_seconds=5.0):
    print(f"🔒 Planting Sovereign Canary...")
    plant_time = time.time()
    nano_key = hashlib.sha256(str(target_delta_seconds).encode('utf-8')).hexdigest()
    encrypted_msg = ''.join(format(ord(c) ^ int(nano_key[i%len(nano_key)], 16), 'x') for i, c in enumerate(secret_msg))
    canary_data = {
        "encrypted_msg": encrypted_msg,
        "plant_time": plant_time,
        "target_delta": target_delta_seconds
    }
    with open('canary_payload.json', 'w') as f:
        json.dump(canary_data, f)
    print(f"✅ Canary planted. Valid for {target_delta_seconds} seconds.")
    print(f"💾 Payload saved to 'canary_payload.json'")
    return canary_data

def verify_and_decrypt_canary():
    print("⏳ Checking Canary...")
    try:
        with open('canary_payload.json', 'r') as f:
            canary_data = json.load(f)
    except FileNotFoundError:
        print("❌ ERROR: Canary payload not found.")
        return

    current_time = time.time()
    plant_time = canary_data['plant_time']
    target_delta = canary_data['target_delta']
    actual_elapsed = current_time - plant_time
    time_diff = abs(actual_elapsed - target_delta)
    
    if time_diff < 0.5:
        print("✅ SUCCESS! The time was perfect.")
        nano_key = hashlib.sha256(str(target_delta).encode('utf-8')).hexdigest()
        decrypted_chars = []
        for i, byte in enumerate(bytes.fromhex(canary_data['encrypted_msg'])):
            key_byte = int(nano_key[i % len(nano_key)], 16)
            decrypted_chars.append(chr(byte ^ key_byte))
        decrypted_msg = ''.join(decrypted_chars)
        print(f"📜 Message: {decrypted_msg}")
    else:
        print("🚨 ALARM! Time is incorrect.")
        print(f"⏱️ Expected: {target_delta}s | Actual: {actual_elapsed}s")
        print("🛑 Data is compromised or accessed too early/late.")
        print("📡 Sending alarm to Sovereign Server...")

if __name__ == "__main__":
    create_sovereign_canary("INTRUDER ALERT: AI Agent detected in sector 7.", 5.0)
    print("\n⏳ Waiting 5 seconds before verification...")
    time.sleep(5)
    verify_and_decrypt_canary()

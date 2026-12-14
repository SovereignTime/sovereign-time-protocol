import hashlib
import time

def create_nano_lock(secret_message, wait_seconds=5):
    print(f"🔒 Locking message: '{secret_message}'")
    print(f"⏳ Waiting {wait_seconds} seconds... (Do not close this script!)\n")
    
    # 1. Record the exact start time
    start_time = time.time()
    
    # 2. Wait for the required interval
    time.sleep(wait_seconds)
    
    # 3. Record the exact end time (with high precision)
    end_time = time.time()
    
    # 4. Create the "Nano-Key" by hashing the time difference
    time_delta = end_time - start_time
    nano_key = hashlib.sha256(str(time_delta).encode('utf-8')).hexdigest()
    
    # 5. Encrypt the message using the key (simplified XOR for demonstration)
    # We use base 16 (Hex) because the key is a hex string
    encrypted_msg = ''.join(format(ord(c) ^ int(nano_key[i%len(nano_key)], 16), 'x') for i, c in enumerate(secret_message))
    
    print(f"🔐 Message Locked with Nano-Key: {nano_key[:16]}...")
    print(f"💾 You must enter the EXACT delta time to unlock.")
    
    return encrypted_msg, time_delta

def unlock_nano_lock(encrypted_msg, entered_delta):
    # 1. Recreate the key from the entered delta
    computed_key = hashlib.sha256(str(entered_delta).encode('utf-8')).hexdigest()
    
    # 2. Try to decrypt
    try:
        # Convert the hex string back to bytes
        decrypted_bytes = bytes.fromhex(encrypted_msg)
        
        # Reverse the XOR using the computed key
        decrypted_chars = []
        for i, byte in enumerate(decrypted_bytes):
            key_byte = int(computed_key[i % len(computed_key)], 16)
            decrypted_chars.append(chr(byte ^ key_byte))
            
        decrypted_msg = ''.join(decrypted_chars)
        
        print("✅ SUCCESS! The time was perfect.")
        print(f"📜 Message: {decrypted_msg}")
        
    except Exception as e:
        print("❌ FAILED. The time was off.")
        print(f"🛑 Access Denied. Error: {e}")

# --- How to use it ---

# 1. Create the lock
msg = "We protect the truth."
locked_data, delta = create_nano_lock(msg, 5)

# 2. Unlock it
unlock_nano_lock(locked_data, delta)



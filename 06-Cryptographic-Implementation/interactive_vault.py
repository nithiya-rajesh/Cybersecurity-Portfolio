from cryptography.fernet import Fernet
import hashlib

def run_vault():
    print("--- 🛡️ Interactive Secure Vault ---")
    
    # 1. Setup the Encryption Key
    key = Fernet.generate_key()
    cipher_suite = Fernet(key)
    
    # 2. Get User Input
    user_message = input("\nEnter the secret message you want to protect: ")
    
    # Convert string to bytes for processing
    data_bytes = user_message.encode()

    # 3. Generate Integrity Hash (SHA-256)
    original_hash = hashlib.sha256(data_bytes).hexdigest()

    # 4. Perform Encryption
    encrypted_text = cipher_suite.encrypt(data_bytes)

    # --- Display Results ---
    print("\n[+] ENCRYPTION COMPLETE")
    print(f"    Secret Key:  {key.decode()}")
    print(f"    Ciphertext:  {encrypted_text.decode()}")
    print(f"    SHA-256 Hash: {original_hash}")

    print("\n" + "="*40)
    input("Press Enter to simulate receiving and decrypting the data...")
    print("="*40)

    # 5. Perform Decryption
    try:
        decrypted_bytes = cipher_suite.decrypt(encrypted_text)
        decrypted_message = decrypted_bytes.decode()
        
        # 6. Verify Integrity
        new_hash = hashlib.sha256(decrypted_bytes).hexdigest()
        
        print(f"\n[+] DECRYPTION SUCCESSFUL")
        print(f"    Recovered Message: {decrypted_message}")
        
        if original_hash == new_hash:
            print("✅ INTEGRITY CHECK: PASSED (The data is authentic and untampered.)")
        else:
            print("❌ INTEGRITY CHECK: FAILED (The data has been modified!)")
            
    except Exception as e:
        print(f"\n[!] ERROR: Decryption failed. {e}")

if __name__ == "__main__":
    run_vault()
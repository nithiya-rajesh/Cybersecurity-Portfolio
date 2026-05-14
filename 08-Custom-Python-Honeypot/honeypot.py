import socket
import datetime

# Configuration
PORT = 2323  # We use 2323 to avoid conflicts, in production you'd use 23
LOG_FILE = "honeypot_log.txt"

def start_honeypot():
    # Create a TCP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('0.0.0.0', PORT))
    server_socket.listen(5)

    print(f"[*] Honeypot active on port {PORT}...")
    print(f"[*] Monitoring for malicious connection attempts...")

    while True:
        client_socket, client_address = server_socket.accept()
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        log_entry = f"[{timestamp}] ALERT: Connection attempt from {client_address[0]}:{client_address[1]}\n"
        print(log_entry.strip())

        # Save to log file
        with open(LOG_FILE, "a") as f:
            f.write(log_entry)

        # Simulate a fake login prompt to capture credentials
        try:
            client_socket.send(b"User: ")
            username = client_socket.recv(1024).decode().strip()
            client_socket.send(b"Password: ")
            password = client_socket.recv(1024).decode().strip()
            
            cred_log = f"    -> Captured Credentials: {username} / {password}\n"
            print(cred_log.strip())
            
            with open(LOG_FILE, "a") as f:
                f.write(cred_log)
                
            client_socket.send(b"Error: Connection timed out.\n")
        except Exception as e:
            print(f"[!] Error handling client: {e}")
        finally:
            client_socket.close()

if __name__ == "__main__":
    start_honeypot()
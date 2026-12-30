import socket
import sys
from cryptography.fernet import Fernet

HOST = "127.0.0.1"
PORT = 5001
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


def main():
    if len(sys.argv) != 2:
        print("Usage: python sender/sender.py <filename>")
        return

    filename = sys.argv[1]

    try:
        # Load encryption key
        with open("secret.key", "rb") as key_file:
            key = key_file.read()

        fernet = Fernet(key)

        # Read the selected file
        with open(filename, "rb") as file:
            original_data = file.read()

        if not original_data:
            print("[-] Cannot send an empty file.")
            return

        # Encrypt file
        encrypted_data = fernet.encrypt(original_data)

        if len(encrypted_data) > MAX_FILE_SIZE:
            print("[-] Encrypted file is too large.")
            return

        print(f"[+] File '{filename}' encrypted successfully.")

        # Prepare file-size header
        header = len(encrypted_data).to_bytes(8, byteorder="big")

        # Connect and send encrypted data
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sender:
            sender.settimeout(10)
            sender.connect((HOST, PORT))
            sender.sendall(header)
            sender.sendall(encrypted_data)

        print("[+] Encrypted file sent successfully!")

    except FileNotFoundError:
        print("[-] Encryption key or source file not found.")

    except ValueError as error:
        print(f"[-] Invalid encryption key or file data: {error}")

    except OSError as error:
        print(f"[-] Network or file error: {error}")


if __name__ == "__main__":
    main()

import socket
from cryptography.fernet import Fernet, InvalidToken

HOST = "127.0.0.1"
PORT = 5001
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


def receive_exact(connection, size):
    data = bytearray()

    while len(data) < size:
        chunk = connection.recv(min(4096, size - len(data)))

        if not chunk:
            raise ConnectionError("Sender disconnected during transfer.")

        data.extend(chunk)

    return bytes(data)


def main():
    try:
        # Load encryption key
        with open("secret.key", "rb") as key_file:
            key = key_file.read()

        fernet = Fernet(key)

        # Start receiver
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind((HOST, PORT))
            server.listen(1)

            print("[+] Receiver is listening...")

            connection, address = server.accept()

            with connection:
                print(f"[+] Connected to: {address}")

                header = receive_exact(connection, 8)
                file_size = int.from_bytes(header, byteorder="big")

                if file_size <= 0 or file_size > MAX_FILE_SIZE:
                    raise ValueError("Invalid or oversized file.")

                encrypted_data = receive_exact(connection, file_size)

                print("[+] Encrypted file received.")

                decrypted_data = fernet.decrypt(encrypted_data)

                with open("receiver/received_file.txt", "wb") as file:
                    file.write(decrypted_data)

                print("[+] File decrypted successfully!")
                print("[+] File saved as receiver/received_file.txt")

    except FileNotFoundError:
        print("[-] Encryption key or required file not found.")

    except ValueError as error:
        print(f"[-] {error}")

    except ConnectionError as error:
        print(f"[-] Transfer interrupted: {error}")

    except InvalidToken:
        print("[-] Decryption failed. Invalid key or corrupted data.")

    except OSError as error:
        print(f"[-] Network or file error: {error}")


if __name__ == "__main__":
    main()

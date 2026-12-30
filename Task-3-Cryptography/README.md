# Task 3 – Cryptography: Secure File Sharing System

## Project Overview

As part of my CODSOFT Cybersecurity Internship, I developed a Python-based Secure File Sharing System that demonstrates file encryption and decryption using symmetric cryptography.

The project uses Fernet encryption to protect file contents before transferring them from a sender to a receiver through TCP socket communication.

## Project Structure

```text
Task 3 - Cryptography/
│
├── sender/
│   └── sender.py
│
├── receiver/
│   └── receiver.py
│
└── README.md
```

## Technologies Used

- Python
- Cryptography Library
- Fernet Symmetric Encryption
- TCP Socket Programming
- Kali Linux

## Features

- Encrypts files before transmission.
- Transfers encrypted data using TCP sockets.
- Decrypts received files using Fernet.
- Supports command-line file selection.
- Includes basic error handling.
- Validates file size before transfer.

## How It Works

**1. Sender**
- Reads the selected file.
- Encrypts its contents using Fernet.
- Establishes a TCP connection.
- Sends the encrypted file data to the receiver.

**2. Receiver**
- Listens for an incoming TCP connection.
- Receives the encrypted file data.
- Decrypts the data using the shared secret key.
- Saves the decrypted file.

## Execution

Start the receiver first:

```bash
python receiver/receiver.py
```

Then run the sender in another terminal:

```bash
python sender/sender.py secret.txt
```

The received file is saved as:

```text
receiver/received_file.txt
```

## Verification

The original and received files were compared using:

```bash
cmp secret.txt receiver/received_file.txt
```

No output from the command indicates that both files are identical.

## Key Learning Outcomes

- Understanding symmetric encryption.
- Practical use of the Fernet cryptography library.
- Python socket programming.
- TCP client-server communication.
- Encrypted file transfer and decryption.
- File integrity verification.

## Security Note

This is an educational project. The sender and receiver use a pre-shared secret key. The key must be securely distributed and must never be uploaded to a public repository.

The prototype does not implement TLS or independent sender authentication, so it should not be used for production file transfers.

## Internship

**CODSOFT Cybersecurity Internship**

**Task:** Task 3 – Cryptography

## LinkedIn Demonstration

Watch the practical demonstration of this project on LinkedIn:

🔗 **[View Project Demonstration on LinkedIn](https://lnkd.in/p/gqHB-zEh)**

The video demonstrates the sender and receiver workflow, encrypted file transfer, successful decryption, and file integrity verification.

**Project:** Secure File Sharing System Using Python

Learning through practical implementation and hands-on cybersecurity projects.

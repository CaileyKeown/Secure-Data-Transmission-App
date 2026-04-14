# Secure Data Transmission App

## Overview
This project is a simple Python program that demonstrates secure data transmission with:
- user login
- role-based access control
- SHA-256 hashing
- AES encryption/decryption
- digital signatures

The user enters a message. The program hashes the message, encrypts it, decrypts it, compares hashes to verify integrity, and then signs the message with a private key to demonstrate digital signatures.

## Requirements
- Python 3
- cryptography library

Install with:

```bash
pip install cryptography


CIA Triad Explanation

Confidentiality

Confidentiality means keeping data private from unauthorized users. In this program, confidentiality is achieved by encrypting the message using AES. This ensures that even if someone sees the data, they cannot read it without the key.

Integrity

Integrity means making sure the data has not been changed. This program uses SHA-256 hashing to check integrity. It hashes the original message and then hashes the decrypted message. If both hashes match, the data was not altered.

Availability

Availability means that data is accessible when needed. This program ensures availability because authorized users can decrypt and access the message when required.

Entropy and Key Generation

Entropy refers to randomness, which is important for creating secure keys. If keys are predictable, they can be guessed or broken.

In this program, the AES encryption key and nonce are randomly generated. The RSA public and private keys are also generated automatically. This randomness makes the encryption and signatures stronger and more secure.
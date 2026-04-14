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
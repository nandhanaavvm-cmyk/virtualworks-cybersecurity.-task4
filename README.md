# File Protection Utility

A Python utility created for **Task 4** of the VirtualWorks Cyber Security Internship. It converts file content into a protected format and restores it back when provided with the matching passphrase.

## How It Works
- Derives a key stream from the user's passphrase via SHA-256 and applies a byte-wise XOR transformation followed by Base64 encoding to protect the file.
- Reverses the Base64 encoding and applies the same XOR key stream to restore the original file content.

## Usage
```bash

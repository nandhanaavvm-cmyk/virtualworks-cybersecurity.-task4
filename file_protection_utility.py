import hashlib
import os


def derive_key(passphrase: str) -> bytes:
    """Derive a 32-byte key from a passphrase using SHA-256."""
    return hashlib.sha256(passphrase.encode("utf-8")).digest()


def xor_bytes(data: bytes, key: bytes) -> bytes:
    """Apply repeating-key XOR transformation to bytes."""
    key_len = len(key)
    return bytes(b ^ key[i % key_len] for i, b in enumerate(data))


def protect_file(input_path: str, output_path: str, passphrase: str) -> None:
    """Protect a file by XORing its contents and encoding with Base64."""
    with open(input_path, "rb") as f:
        raw_data = f.read()

    key = derive_key(passphrase)
    transformed = xor_bytes(raw_data, key)
    encoded_data = base64.b64encode(transformed)

    with open(output_path, "wb") as f:
        f.write(encoded_data)


def restore_file(protected_path: str, output_path: str, passphrase: str) -> None:
    """Restore a protected file back to its original content."""
    with open(protected_path, "rb") as f:
        encoded_data = f.read()

    decoded_data = base64.b64decode(encoded_data)
    key = derive_key(passphrase)
    restored_data = xor_bytes(decoded_data, key)

    with open(output_path, "wb") as f:
        f.write(restored_data)


def main() -> None:
    print("=== File Protection Utility ===")
    print("1. Protect (Encode/Obscure) a file")
    print("2. Restore a protected file")
    choice = input("Choose an option (1 or 2): ").strip()

    if choice == "1":
        src = input("Enter path to input file: ").strip().strip('"')
        if not os.path.isfile(src):
            print("Error: Input file not found.")
            return
        dest = input("Enter output path for protected file (e.g., protected.dat): ").strip().strip('"')
        passphrase = input("Enter passphrase: ")
        if not passphrase:
            print("Error: Passphrase cannot be empty.")
            return

        protect_file(src, dest, passphrase)
        print(f"Success: Protected file saved to '{dest}'.")

    elif choice == "2":
        src = input("Enter path to protected file: ").strip().strip('"')
        if not os.path.isfile(src):
            print("Error: Protected file not found.")
            return
        dest = input("Enter output path for restored file: ").strip().strip('"')
        passphrase = input("Enter passphrase: ")
        if not passphrase:
            print("Error: Passphrase cannot be empty.")
            return

        try:
            restore_file(src, dest, passphrase)
            print(f"Success: Restored file saved to '{dest}'.")
        except Exception as exc:
            print(f"Error: Could not restore file ({exc}). Check the passphrase and file format.")

    else:
        print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()ity.-task4

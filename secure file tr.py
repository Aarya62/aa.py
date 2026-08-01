from cryptography.fernet import Fernet
import os

KEY_FILE = "secret.key"

# Generate key
def generate_key():
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as f:
        f.write(key)

# Load key
def load_key():
    return open(KEY_FILE, "rb").read()

# Encrypt file
def encrypt_file(filename):
    key = load_key()
    fernet = Fernet(key)

    with open(filename, "rb") as file:
        data = file.read()

    encrypted = fernet.encrypt(data)

    with open(filename + ".enc", "wb") as file:
        file.write(encrypted)

    print("✅ File Encrypted Successfully!")

# Decrypt file
def decrypt_file(filename):
    key = load_key()
    fernet = Fernet(key)

    with open(filename, "rb") as file:
        data = file.read()

    decrypted = fernet.decrypt(data)

    new_name = filename.replace(".enc", "_decrypted.txt")

    with open(new_name, "wb") as file:
        file.write(decrypted)

    print("✅ File Decrypted Successfully!")

# Main Menu
if __name__ == "__main__":

    if not os.path.exists(KEY_FILE):
        generate_key()

    while True:
        print("\n===== Secure File Transfer =====")
        print("1. Encrypt File")
        print("2. Decrypt File")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            file = input("Enter file name: ")
            encrypt_file(file)

        elif choice == "2":
            file = input("Enter encrypted file name: ")
            decrypt_file(file)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid Choice")
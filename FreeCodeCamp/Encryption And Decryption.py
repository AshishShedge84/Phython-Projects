def encrypt(text, shift):
    encrypted = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            encrypted += chr((ord(char) - base + shift) % 26 + base)
        else:
            encrypted += char
    return encrypted

def decrypt(text, shift):
    decrypted = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            decrypted += chr((ord(char) - base - shift) % 26 + base)
        else:
            decrypted += char
    return decrypted

print("Choose an option:")
print("1. Encrypt")
print("2. Decrypt")
choice = input("Enter 1 or 2: ")

shift = 3

if choice == "1":
    plain_text = input("Enter text to encrypt: ")
    encrypted_text = encrypt(plain_text, shift)
    print("Encrypted:", encrypted_text)

elif choice == "2":
    encrypted_text = input("Enter text to decrypt: ")
    decrypted_text = decrypt(encrypted_text, shift)
    print("Decrypted:", decrypted_text)

else:
    print("Invalid choice.")

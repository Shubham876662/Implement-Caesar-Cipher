def encrypt(text, shift):
    result = ""
    
    for char in text:
        if char.isalpha():
            # Uppercase aur lowercase alag handle
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char   # spaces ya symbols same rahenge
            
    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


def main():
    print("===== Caesar Cipher Program =====")
    print("1. Encrypt")
    print("2. Decrypt")
    
    choice = input("Enter choice (1/2): ")
    
    message = input("Enter your message: ")
    shift = int(input("Enter shift value: "))
    
    if choice == '1':
        encrypted = encrypt(message, shift)
        print("Encrypted Message:", encrypted)
        
    elif choice == '2':
        decrypted = decrypt(message, shift)
        print("Decrypted Message:", decrypted)
        
    else:
        print("Invalid Choice")


if __name__ == "__main__":
    main()

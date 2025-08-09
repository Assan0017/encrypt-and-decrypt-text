def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char  
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)  


message = input("Enter your message: ")

try:
    shift = int(input("Enter shift value (e.g., 3): "))
except ValueError:
    print("Invalid shift value. Please enter a number.")
    exit()


encrypted_message = encrypt(message, shift)
print("Encrypted message:", encrypted_message)


decrypted_message = decrypt(encrypted_message, shift)
print("Decrypted message:", decrypted_message)

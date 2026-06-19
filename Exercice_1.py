
full_name = "Godspower chigbundu okechi"

first_name = full_name.split()[0]

shift = len("Godspower")
def encrypt(text, shift):
    encrypted_text = ""
    for char in text:
        if char.isalpha():

            if char.isupper():
                new_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                new_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            encrypted_text += new_char

        else:
            encrypted_text += char
    return encrypted_text
def decrypt(text, shift):
    decrypted_text = ""
    for char in text:
        if char.isalpha():
            if char.isupper():
                new_char = chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            else:
                new_char = chr((ord(char) - ord('a') - shift) % 26 + ord('a'))

            decrypted_text += new_char

        else:
            decrypted_text += char

    return decrypted_text

encrypted_name = encrypt(full_name, shift)
decrypted_name = decrypt(encrypted_name, shift)

print("Full Name:", full_name)
print("First Name:", first_name)
print("Shift Value:", shift)
print("Encrypted Name:", encrypted_name)
print("Decrypted Name:", decrypted_name)
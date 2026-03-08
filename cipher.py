import os

def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            #shifts upper and lowercase letters seperatly
            ascii_offset = 65 if char.isupper() else 97
            result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
        else:
            result += char #keeps spaces and punction the same
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)            


def crack(text):
    for i in range(1, 26):
        #i is current shift
        result = decrypt(text, i)
        print(f"shift {i}: {result}")

while True:
    os.system("clear")
    print("--- Caeser Cipher ---")

    choice = input("Would you like to (e)ncrypt, (d)ecrypt or (c)rack? (or q to quit): ")

    if choice == "q":
        break
    elif choice == "e":
        ciphertext = input("enter the text you would like to encrypt: ")
        shift = int(input("enter shift amount: "))

        print(encrypt(ciphertext, shift))
        input("press enter to continue... ")
    elif choice == "d":
        ciphertext = input("enter the text you would like to decrypt: ")
        shift = int(input("enter shift amount: "))

        print(decrypt(ciphertext, shift))
        input("press enter to continue... ")
    elif choice == "c":
        ciphertext = input("enter the text you would like to crack: ")

        crack(ciphertext)
        input("press enter to continue... ")



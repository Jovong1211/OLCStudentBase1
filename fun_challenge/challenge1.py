#Caesar Encryption

#show the algorithm for encryption and decryption

#put this int0 a function

alphabets = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
key = int(input("What key? "))
input_letter = input("What letter").upper()

def encrypt_letter(alphabets, key, input_letter):
    if input_letter in alphabets:
        pos_before = alphabets.index(input_letter)
        pos_after = (pos_before + key) % 26 # handle wrap around
        encrypted_letter = alphabets[pos_after]

        return encrypted_letter
    else:
        return input_letter #Whatever you give me i give you back

def decrypt_letter(alphabets, key, input_letter):
    if input_letter in alphabets:

        pos_before = alphabets.index(input_letter)
        pos_after = (pos_before - key) % 26
        encrypted_letter = alphabets[pos_after]

        return encrypted_letter
    else:
        return input_letter
def encrypt_sentence(alphabets,key, sentence):
    out_encrypt = ""


    for char in sentence:
        out_encrypt = out_encrypt + encrypt_letter(alphabets, key, char)

    return out_encrypt


def decrypt_sentence(alphabets,key, sentence):
    out_decrypt = ""


    for char in sentence:
        out_decrypt = out_decrypt + decrypt_letter(alphabets, key, char)

    return out_decrypt



# output = encrypt_letter(alphabets, key, input_letter)
# print(output)

# decout = decrypt_letter(alphabets, key, output)
# print(decout)

# s = "SINGAPORE IS HAPPY ISLAND"
# outword = encrypt_sentence(alphabets, key, s)
# print(outword)

# decrypted = decrypt_sentence(alphabets, key, outword)
# print(decrypted)
#singapore
def menu():
    print("------OPTIONS------")
    print("1 = Set Key")
    print("2 = Encrypt")
    print("3 = Decrypt")

while True:
    menu()
    choice = int(input("Choose Option: "))
    if choice == 1:
        key = input("What is the key? ")
    elif choice == 2:
        sentence = input("What is your sentence to encrypt").upper()
        encrypted = encrypt_sentence(alphabets, key, sentence)

        print(f"Encrypted = {encrypted}")
    elif choice == 3:
        sentence = input("What is your sentence to decrypt? ").upper()
        decrypted = decrypt_sentence(alphabets, key, sentence)

        print(f"Decrypted = {decrypted}")
    elif choice == "4":
        print("Okay bye bye!")
        break
    else:
        print("Sorry, not a valid option.Please try again")
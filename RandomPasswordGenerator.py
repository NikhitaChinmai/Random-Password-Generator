import random
import string

def generate_random_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return password

if _name_ == "_main_":
    while True:
        try:
            length_str = input("Enter the desired length of the password (e.g., 12): ")
            length = int(length_str)
            if length <= 0:
                print("Length of the password must be greater than 0.")
            else:
                break
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    password = generate_random_password(length)
    print("Generated password:", password)

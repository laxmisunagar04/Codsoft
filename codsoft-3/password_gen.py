import random
import string

def generate_password(length):
    # Characters to choose from: letters, digits, and punctuation
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("🔑 Welcome to the Password Generator 🔑")
    try:
        length = int(input("Enter the desired length of your password: "))
        if length < 4:
            print("⚠️ Password length should be at least 4 characters.")
            return
        password = generate_password(length)
        print("\n✅ Your Generated Password is: ", password)
    except ValueError:
        print("⚠️ Please enter a valid number.")

if __name__ == "__main__":
    main()

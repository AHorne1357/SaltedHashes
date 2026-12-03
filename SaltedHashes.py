from argon2 import PasswordHasher

# Configure Argon2id
hasher = PasswordHasher(
    time_cost=3,
    memory_cost=65536,
    parallelism=4,
    hash_len=32,
    salt_len=16
)

# Read your stronger password list
with open("strong_passwords.txt", "r", encoding="utf-8") as file:
    passwords = [
        line.rstrip("\r\n")
        for line in file
        if line.rstrip("\r\n")
    ]

# Hash each password and save the results
with open("strong_hashes.txt", "w", encoding="utf-8") as output:

    for password in passwords:

        # Generate a unique salted Argon2id hash
        password_hash = hasher.hash(password)

        # Save the hash
        output.write(password_hash + "\n")

print("Password hashing completed!")
print("Total passwords processed:", len(passwords))
print("Results saved in strong_hashes.txt")

from cryptography.fernet import Fernet

# Generate a key
key = Fernet.generate_key()

# Print the key (optional, for debugging or storing purposes)
print(f"Generated Key: {key.decode()}")

# Initialize the Fernet cipher suite
cipher_suite = Fernet(key)

# Define the message to encrypt
message = b"Hello, World!"

# Encrypt the message
encrypted_message = cipher_suite.encrypt(message)
print(f"Encrypted Message: {encrypted_message.decode()}")

# Decrypt the message
decrypted_message = cipher_suite.decrypt(encrypted_message)
print(f"Decrypted Message: {decrypted_message.decode()}")

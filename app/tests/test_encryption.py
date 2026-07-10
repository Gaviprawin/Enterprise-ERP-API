from app.core.encryption import encrypt_data, decrypt_data

text = "EnterpriseERP"

encrypted = encrypt_data(text)
print("Encrypted:", encrypted)

decrypted = decrypt_data(encrypted)
print("Decrypted:", decrypted)
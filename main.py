import cryptography
from cryptography.fernet import Fernet

def password():
  password = input("Enter password")
  pass_name = input("Enter password name")
  key = Fernet.generate_key()
  cipher_suite = Fernet(key)
  cipher_text = cipher_suite.encrypt(password.encode())

with open(f"{pass_name}.txt", "wb") as file:
  file.write(key + b"\n" + cipher_text)
  print("Password saved successfully.")

def retrieve__password():
  pass_name_retrieve = input("Enter password name to retrieve")
  with open(f"{pass_name_retrieve}.txt", "rb") as file:
    key1 = file.readline().strip()
    cipher_text1 = file.readline().strip()
    cipher_suite1 = Fernet(key1)
    plain_text = cipher_suite1.decrypt(cipher_text1)
    print("Your password is:", plain_text.decode())

choice = input("Do you want to (s)ave a new password or (r)etrieve an existing one? (s/r): ").lower()
if choice == 's' :
  password()
elif choice == 'r':
  retrieve_password()

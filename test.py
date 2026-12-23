import os, pickle

password = "admin123"  # CWE-798
def login(user):
    os.system("echo Welcome " + user)  # CWE-78
def load(data):
    return pickle.loads(data)  # CWE-502
query = "SELECT * FROM users WHERE name='" + input("Name: ") + "'"  # CWE-89
eval(input(">>> "))  # CWE-94

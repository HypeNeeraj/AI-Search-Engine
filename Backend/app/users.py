# import bcrypt

# # Store hashed password manually (hash once, store string)
# hashed_pw = bcrypt.hashpw("admin123".encode(), bcrypt.gensalt()).decode()

# fake_users = {
#     "admin@example.com": {
#         "email": "admin@example.com",
#         "password": hashed_pw,
#         "name": "Admin User"
#     }
# }

# def verify_user(email: str, password: str):
#     user = fake_users.get(email)
#     if not user:
#         return None

#     if bcrypt.checkpw(password.encode(), user["password"].encode()):
#         return user

#     return None

import bcrypt
from fastapi import HTTPException
from .auth import create_jwt_token

fake_users = {
    "admin@example.com": {
        "email": "admin@example.com",
        "password": bcrypt.hashpw("admin123".encode(), bcrypt.gensalt()).decode()
    }
}

def login_user(email: str, password: str):
    user = fake_users.get(email)

    if not user:
        raise HTTPException(401, "Invalid credentials")

    if not bcrypt.checkpw(password.encode(), user["password"].encode()):
        raise HTTPException(401, "Invalid credentials")

    return user

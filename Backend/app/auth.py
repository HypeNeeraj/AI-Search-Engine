# from datetime import datetime, timedelta
# from jose import jwt, JWTError
# from fastapi import Depends, HTTPException
# from fastapi.security import OAuth2PasswordBearer

# from .config import JWT_SECRET, JWT_ALGO, JWT_EXP_MINUTES

# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# def create_token(data: dict):
#     to_encode = data.copy()
#     expire_time = datetime.utcnow() + timedelta(minutes=JWT_EXP_MINUTES)
#     to_encode.update({"exp": expire_time})
#     return jwt.encode(to_encode, JWT_SECRET, algorithm=JWT_ALGO)

# def verify_token(token: str = Depends(oauth2_scheme)):
#     try:
#         payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGO])
#         return payload
#     except JWTError:
#         raise HTTPException(status_code=401, detail="Invalid or expired token")

from datetime import datetime, timedelta
import jwt
from fastapi import HTTPException, Depends, Header
from .config import JWT_SECRET, JWT_ALGO, JWT_EXP_MINUTES

def create_jwt_token(email: str):
    payload = {
        "sub": email,
        "exp": datetime.utcnow() + timedelta(minutes=JWT_EXP_MINUTES)
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGO)

def verify_jwt_token(authorization: str = Header(None)):
    if authorization is None:
        raise HTTPException(status_code=401, detail="Missing token")

    token = authorization.split(" ")[1]

    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGO])
        return payload["sub"]
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

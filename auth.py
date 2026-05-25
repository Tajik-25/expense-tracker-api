from passlib.context import CryptContext
from jose import jwt
from sqlalchemy.orm import Session
from models import Users
from fastapi.security import OAuth2PasswordBearer
from database import get_db
from fastapi import Depends
pwd_context = CryptContext(schemes=["bcrypt"],deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
SECRET_KEY = "tajik tungi"
ALGORITHM = "HS256"
def hash_password(password:str):
    return pwd_context.hash(password)
def verify_password(plain_password,hashed_password):
    return pwd_context.verify(plain_password,hashed_password)
def create_access_token(data:dict):
    token = jwt.encode(data,SECRET_KEY,algorithm=ALGORITHM)
    return token
def decode_token(token:str):
    data = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
    return data
def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db)):
     payload = decode_token(token)
     email = payload.get("sub")
     user = db.query(Users).filter(Users.email == email).first()
     return user
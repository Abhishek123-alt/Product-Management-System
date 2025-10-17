from datetime import datetime, timedelta
import logging
import os
# import jwt
from fastapi import HTTPException
from jwt import jwt

from database_config import get_db
from passlib.context import CryptContext

# initialise the password hashed
pwd_context = CryptContext(['bcrypt'])


def get_hashed_password(password):
    return pwd_context.hash(password)

def verify_password(password, hash_password):
    return pwd_context.verify(password, hash_password)

def get_current_user(token: str):

    try:
        db = get_db()
        data = jwt.decode(token, key=os.getenv('JWT_KEY'), alg=os.getenv('JWT_ALGORITHM'))
        email = data.get('email')
        if email is None:
            raise HTTPException(status_code=400, detail="In-valid Token")

        user = db['users'].find_one({"email": email})

        # check is user exist or not against the token
        if not user:
            raise HTTPException(status_code=400, detail="In-valid Token")

        return user

    except Exception as e:
        logging.error(f"Error while verifying user token ----> {e}")
        return HTTPException(status_code=500, detail="Something went wrong. Please try again after some time.")


def signup_view(payload):
    try:
        # get db instance to perform database operation
        db = get_db()

        # check user exist or not with the email-id
        user = db['users'].find_one({"email": payload.email})
        if user:
            raise HTTPException(status_code=400, detail="User with the Email-Id already exist.")

        hashed_password = get_hashed_password(payload.password)

        # if everything goes well create user
        db['users'].insert_one({"email": payload.email, "password": hashed_password})

        return HTTPException(status_code=201, detail="User created successfully.")

    except Exception as e:
        logging.error(f"Error while registering the user ----> {e}")
        return HTTPException(status_code=500, detail="Something went wrong. Please try again after some time.")


def login_view(payload):

    try:
        db = get_db()

        user = db['user'].find_one({"email": payload.email})

        # check if user exist or not
        if not user:
            return HTTPException(status_code=404, detail="User with the given credential does not Found.")

        # verify the password
        pass_verify = verify_password(payload.password, user.password)
        if not pass_verify:
            return HTTPException(status_code=404, detail="Entered Password is incorrect. Please enter the correct Password.")

        # if everything goes well return the access token
        data = {"sub": payload.get('email'), "to_expiry": datetime.utcnow() + timedelta(os.getenv('JWT_EXPIRY_TIME'))}
        access_token = jwt.encode(payload=data, key=os.getenv('JWT_KEY'), alg=os.getenv('JWT_ALGORITHM'))

        return {"message": "User logged-in successfully", "access_token": access_token}

    except Exception as e:
        logging.error(f"Error while user login ---> {e}")
        return HTTPException(status_code=500, detail="Something went wrong. Please try again after some time.")



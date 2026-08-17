from fastapi import status
from fastapi import HTTPException
from app.repository.user_repository import get_user_by_email, create_user
from app.security.hashing import verify_password


def login_details_validation(email, login_password):

    user = get_user_by_email(email)
    if not user:
        raise HTTPException(status_code = 401, detail = "User Not Found")

    if verify_password(login_password, user['password']):
        raise HTTPException(status_code=200, detail = "Login Successfully")

    raise HTTPException(status_code=401, detail="Invalid password")


def register_user_service(first_name, last_name, email, login_password):
    return create_user(first_name, last_name, email, login_password)
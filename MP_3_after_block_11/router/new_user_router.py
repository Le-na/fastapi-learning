from fastapi import APIRouter

from data.auth import RegisterUser, register_user, LoginIn, login

router = APIRouter(
    tags=["auth"]
)


@router.post("/register", status_code=201)
async def create_register_user(new_user: RegisterUser):
    return await register_user(new_user)


@router.post("/login")
async def login_connect(login_in: LoginIn):
    return await login(login_in)

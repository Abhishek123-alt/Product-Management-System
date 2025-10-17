from fastapi import APIRouter

from users.schemas import UserIn
from users.views import signup_view, login_view

router = APIRouter()

@router.post('/signup')
async def signup(payload: UserIn):
    return signup_view(payload)

@router.post('/login')
async def login(payload: UserIn):
    return login_view(payload)
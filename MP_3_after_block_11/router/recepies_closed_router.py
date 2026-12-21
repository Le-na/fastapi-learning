from fastapi import APIRouter, Depends

from data.auth import get_current_user

close_router = APIRouter(
    tags=["recepie"],
    responses={404: {"description": "Not found"}},
    dependencies=[Depends(get_current_user)],
)
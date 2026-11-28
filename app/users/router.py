from fastapi import APIRouter, Depends

from app.auth.service import get_current_user, require_admin
from app.database import get_db
from app.users import service
from app.users.schemas import UserOut

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserOut)
def read_me(user=Depends(get_current_user)):
    return user


@router.get("", response_model=list[UserOut])
def read_users(db=Depends(get_db), admin=Depends(require_admin)):
    return service.get_all_users(db)

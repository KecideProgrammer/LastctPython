from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.security import OAuth2PasswordRequestForm

from app.auth import service
from app.auth.schemas import RegisterRequest, Token
from app.database import get_db
from app.limiter import limiter
from app.users.schemas import UserOut

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserOut, status_code=201)
def register(data: RegisterRequest, db=Depends(get_db)):
    if service.get_user_by_email(db, data.email):
        raise HTTPException(status_code=400, detail="Email уже занят")
    return service.register_user(db, data.email, data.password)


@router.post("/login", response_model=Token)
@limiter.limit("5/minute")
def login(
    request: Request,
    form_data: OAuth2PasswordRequestForm = Depends(),
    db=Depends(get_db),
):
    user = service.authenticate_user(db, form_data.username, form_data.password)
    if user is None:
        raise HTTPException(status_code=401, detail="Неверный email или пароль")
    token = service.create_access_token(user.email)
    return {"access_token": token, "token_type": "bearer"}

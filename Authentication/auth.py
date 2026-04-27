from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models import User
from schemas import UserCreate, OTPVerify
from dependencies import get_db
import pyotp
router = APIRouter(prefix="/auth", tags=["Auth"])
@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):

    secret = pyotp.random_base32()

    new_user = User(username=user.username,password=user.password,otp_secret=secret)

    db.add(new_user)
    db.commit()

    return {
        "message": "User created",
        "otp_secret": secret   # for testing (normally hidden)
    }


@router.post("/generate-otp")
def generate_otp(username: str, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.username == username).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    totp = pyotp.TOTP(user.otp_secret)

    otp = totp.now()

    return {"otp": otp}   # for testing

@router.post("/verify-otp")
def verify_otp(data: OTPVerify, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.username == data.username).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    totp = pyotp.TOTP(user.otp_secret)

    if not totp.verify(data.otp):
        raise HTTPException(status_code=400, detail="Invalid OTP")

    return {"message": "2FA successful"}
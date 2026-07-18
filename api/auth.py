from fastapi import APIRouter
from schemas.user import UserSignup, LoginRequest
from services.auth_service import AuthService

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

auth_service = AuthService()


# ===============================
# SIGNUP
# ===============================

@router.post("/signup")
def signup(user: UserSignup):

    response = auth_service.signup(user)

    return response


# ===============================
# LOGIN
# ===============================

@router.post("/login")
def login(request: LoginRequest):

    response = auth_service.login(
        request.email,
        request.password
    )

    return response
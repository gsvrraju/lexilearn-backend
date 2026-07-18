from pydantic import BaseModel, EmailStr, Field
from typing import Literal
from datetime import datetime


# ==============================
# USER SIGNUP REQUEST SCHEMA
# ==============================

class UserSignup(BaseModel):

    # ---------- Personal Details ----------

    full_name: str = Field(
        ...,
        min_length=3,
        max_length=100,
        description="User Full Name"
    )

    email: EmailStr

    mobile_number: str = Field(
        ...,
        min_length=10,
        max_length=10,
        description="Mobile Number"
    )

    password: str = Field(
        ...,
        min_length=8,
        description="Password"
    )

    confirm_password: str

    native_language: str

    # ---------- Learning Details ----------

    learning_goal: Literal[
        "Improve my career opportunities",
        "Communicate confidently with people",
        "Prepare for job interviews",
        "Prepare for competitive examinations"
    ]

    daily_two_hours: bool

    total_200_hours: bool

    willing_to_learn: bool

    preferred_learning_time: Literal[
        "Morning",
        "Afternoon",
        "Evening"
    ]

    # ---------- Voice Sample ----------

    voice_sample_url: str


# ==============================
# LOGIN REQUEST SCHEMA
# ==============================

class LoginRequest(BaseModel):

    email: EmailStr

    password: str


# ==============================
# USER DATA STORED IN DATABASE
# ==============================

class UserDB(BaseModel):

    user_id: str

    full_name: str

    email: EmailStr

    mobile_number: str

    password: str

    native_language: str

    learning_goal: str

    daily_two_hours: bool

    total_200_hours: bool

    willing_to_learn: bool

    preferred_learning_time: str

    voice_sample_url: str

    created_at: datetime
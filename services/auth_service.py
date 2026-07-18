import uuid
from datetime import datetime, timezone

from services.progress_service import ProgressService
from repositories.user_repository import UserRepository
from utils.password import PasswordManager


class AuthService:

    def __init__(self):
        self.user_repository = UserRepository()
        self.progress_service = ProgressService()

    # =====================================
    # SIGNUP
    # =====================================

    def signup(self, user):

        # -------------------------------
        # Password Validation
        # -------------------------------

        if user.password != user.confirm_password:
            return {
                "success": False,
                "message": "Password and Confirm Password do not match."
            }

        # -------------------------------
        # Check Email Already Exists
        # -------------------------------

        existing_user = self.user_repository.get_user_by_email(user.email)

        if existing_user:
            return {
                "success": False,
                "message": "Email already registered."
            }

        # -------------------------------
        # Generate User ID
        # -------------------------------

        user_id = "USR" + uuid.uuid4().hex[:8].upper()

        # -------------------------------
        # Hash Password
        # -------------------------------

        hashed_password = PasswordManager.hash_password(user.password)

        # -------------------------------
        # Create User Data
        # -------------------------------

        user_data = {
            "user_id": user_id,
            "full_name": user.full_name,
            "email": user.email,
            "mobile_number": user.mobile_number,
            "password": hashed_password,
            "native_language": user.native_language,
            "learning_goal": user.learning_goal,
            "daily_two_hours": user.daily_two_hours,
            "total_200_hours": user.total_200_hours,
            "willing_to_learn": user.willing_to_learn,
            "preferred_learning_time": user.preferred_learning_time,
            "voice_sample_url": user.voice_sample_url,
            "created_at": datetime.now(timezone.utc).isoformat()
        }

        # Save User
        self.user_repository.create_user(user_data)

        # Create initial progress
        self.progress_service.create_progress(user_id)

        return {
            "success": True,
            "message": "Account created successfully.",
            "user_id": user_id
        }

    # =====================================
    # LOGIN
    # =====================================

    def login(self, email, password):

        # -------------------------------
        # Get User
        # -------------------------------

        user = self.user_repository.get_user_by_email(email)

        if user is None:
            return {
                "success": False,
                "message": "Invalid Email"
            }

        # -------------------------------
        # Verify Password
        # -------------------------------

        valid = PasswordManager.verify_password(
            password,
            user["password"]
        )

        if not valid:
            return {
                "success": False,
                "message": "Invalid Password"
            }

        # -------------------------------
        # Login Success
        # -------------------------------

        return {
            "success": True,
            "message": "Login Successful",
            "user": {
                "user_id": user["user_id"],
                "full_name": user["full_name"],
                "email": user["email"],
                "mobile_number": user["mobile_number"],
                "native_language": user["native_language"],
                "learning_goal": user["learning_goal"],
                "preferred_learning_time": user["preferred_learning_time"]
            }
        }
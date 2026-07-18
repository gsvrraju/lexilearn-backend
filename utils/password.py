import bcrypt


class PasswordManager:

    @staticmethod
    def hash_password(password: str) -> str:
        """
        Convert plain password into hashed password.
        """

        salt = bcrypt.gensalt()

        hashed_password = bcrypt.hashpw(
            password.encode("utf-8"),
            salt
        )

        return hashed_password.decode("utf-8")

    @staticmethod
    def verify_password(
        plain_password: str,
        hashed_password: str
    ) -> bool:
        """
        Verify user password during login.
        """

        return bcrypt.checkpw(
            plain_password.encode("utf-8"),
            hashed_password.encode("utf-8")
        )
import bcrypt

class Hash():
    # This turns a password into a secure hash
    @staticmethod
    def bcrypt(password: str):
        # Convert text to bytes
        pwd_bytes = password.encode('utf-8')
        # Generate salt and hash it
        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw(pwd_bytes, salt)
        # Return it as a string to save in MySQL
        return hashed_password.decode('utf-8')

    # This checks if the login password is correct
    @staticmethod
    def verify(plain_password: str, hashed_password: str):
        password_bytes = plain_password.encode('utf-8')
        hashed_bytes = hashed_password.encode('utf-8')
        return bcrypt.checkpw(password_bytes, hashed_bytes)
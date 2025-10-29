from pydantic import BaseModel, EmailStr, constr

class UserSignUpSchema(BaseModel):
    username: constr(min_length=4, max_length=20, pattern="^[A-Za-z0-9_]+$")
    email: EmailStr
    password: constr(min_length=6, max_length=50)

class UserLoginSchema(BaseModel):
    email: EmailStr
    password : str
from fastapi import FastAPI
import login

from fastapi import FastAPI, HTTPException
from model import UserRegister, LoginModel
from database import supabase

app = FastAPI()

# userData={'email':'raj@gmail.com','password':'qwerty'}
@app.get("/")
def home():
    return {"msg": "Hello FastAPI 🚀"}
#
# @app.post("/login")
# def loginfunc(email,password):
#     if email==userData['email'] and password==userData['password']:
#           return {"msg": "Login Successful"}
#     else:
#         return {"msg": "Login Failed"}


@app.post("/login")
def loginfunc(data: LoginModel):
    response = supabase.table("users").select("*").eq("email", data.email).execute()

    if response.data:
        user = response.data[0]

        if user["password"] == data.password:
            return {"msg": "Login Successful"}
        else:
            return {"msg": "Invalid Password"}
    else:
        return {"msg": "User Not Found"}


@app.post("/register")
def register(user: UserRegister):
    data = {
        "name": user.name,
        "email": user.email,
        "password": user.password,
        "phone": user.phone,
        "user_type": user.user_type
    }

    response = supabase.table("users").insert(data).execute()

    if response.data:
        return {"msg": "User registered successfully"}
    else:
        raise HTTPException(status_code=400, detail="Registration failed")
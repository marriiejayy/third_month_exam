from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware 
from dotenv import load_dotenv
from pydantic import BaseModel, Field, EmailStr
from sqlalchemy import text
from database import db
import bcrypt
import uvicorn
import os

load_dotenv()
app = FastAPI(title="Nigeria state API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173", "http://localhost:5176"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Nigeria state API",
        "status": "running",
        "version": "1.0.0"
    }

class SignUp(BaseModel):
    name: str = Field(..., min_length=2, max_length=100, example="Adesina Mariam")
    email: EmailStr = Field(..., example="mariam@gmail.com")
    password: str = Field(..., min_length=6, example="mariam123")

@app.post("/signup", status_code=status.HTTP_201_CREATED)
def sign_up(input: SignUp):
    try:
        check_query = text("""
            SELECT * FROM users_table
            WHERE email = :email                        
        """)
        existing = db.execute(check_query, {"email": input.email}).fetchone()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered. Please login instead."
            )
       
        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw(input.password.encode("utf-8"), salt)
       
        add_user_query = text("""
            INSERT INTO users_table(full_name, email, password_hash)
            VALUES (:name, :email, :password)               
        """)
        db.execute(
            add_user_query,
            {"name": input.name, "email": input.email, "password": hashed_password},
        )
        db.commit()
        return {
            "message": "Account created successfully!",
            "user": {"name": input.name, "email": input.email},
        }
    except HTTPException as e:
        raise e
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Registration failed: {str(e)}"
        )

class Login(BaseModel):
    email: EmailStr = Field(..., example="ajee@gmail.com")
    password: str = Field(..., min_length=6, example="ajee123")

@app.post("/login")
def login(input: Login):
    try:
        login_query = text("""
            SELECT * FROM users_table
            WHERE email = :email            
        """)
        result = db.execute(login_query, {"email": input.email}).mappings().fetchone()
        if not result:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password. Please check and try again.",
            )
   
        stored_password = result["password_hash"]  
      
        if isinstance(stored_password, str):
            stored_password = stored_password.encode("utf-8")
  
        verified_password = bcrypt.checkpw(
            input.password.encode("utf-8"),
            stored_password
        )
        if not verified_password:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
        return {
            "message": "Login successful!",
            "user": {
                "name": result["full_name"],  
                "email": result["email"]
            }
        }
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Login failed: {str(e)}"
        )

@app.get("/states")
def get_states():
    try:
        get_states_query = text("""
            SELECT * FROM states_table
            ORDER BY name
        """)
        result = db.execute(get_states_query).mappings().all()
        if not result:
            return {
                "message": "Nigerian states not showing",
                "count": 0,
                "states": []
            }
        return {
            "message": "States fetched successfully",
            "count": len(result),
            "states": result
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch states: {str(e)}"
        )

@app.get("/health")
def health_check():
    try:   
        db.execute(text("SELECT 1"))
        return {
            "status": "healthy",
            "database": "connected",
            "api": "running"
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)




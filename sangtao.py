from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field
app = FastAPI()
students_list = [{
    "full_name": "Nguyen Van A",
    "email": "vana@example.com",
    "age": 20,
    "phone": "0987654321",
    "note": "muon hoc lop buoi toi"
}]

class Students(BaseModel):
    full_name: str = Field(...)
    email : str = EmailStr
    age : int = Field(...,ge=15, le=60)
    course : str
    phone : str = Field(min_length=10, max_length=10)
    note : str = Field(...,max_length=200)

@app.post("/students")
def new_student(student: Students):
   return{
       "message" : "Đăng ký thành công", "student" : student
   }
    
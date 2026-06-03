import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

app = FastAPI(title="BMI Calculator API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


current_dir = os.path.dirname(os.path.abspath(__file__))

@app.get("/")
def read_index():
    html_path = os.path.join(current_dir, "index.html")
    return FileResponse(html_path)

class BMICalculatorInput(BaseModel):
    weight_kg: float = Field(..., gt=0)
    height_cm: float = Field(..., gt=0)


@app.post("/calculate-bmi")
def calculate_bmi(data: BMICalculatorInput):
    height_m = data.height_cm / 100
    bmi = round(data.weight_kg / (height_m ** 2), 1)
    
    if bmi < 18.5:
        category = "Underweight (thinness)"
    elif 18.5 <= bmi < 25:
        category ="Normal and healthy weight"
    elif 25 <= bmi < 30:
        category = "weight gain"
    else:
        category = "Obesity"
        
    return {"bmi": bmi, "category": category}

from typing import Literal
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from calculator import calculate_loan

app = FastAPI(title="Loan Calculator API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class LoanRequest(BaseModel):
    loan_amount: float = Field(..., gt=0)
    annual_interest: float = Field(..., ge=0, le=100)
    years: float = Field(..., gt=0, le=50)
    mode: Literal["emi", "simple"] = Field(default="emi")


@app.get("/")
def serve_home():
    return FileResponse("index.html")


@app.post("/api/calculate")
def calculate_loan_endpoint(payload: LoanRequest):
    try:
        return calculate_loan(
            loan_amount=payload.loan_amount,
            annual_interest=payload.annual_interest,
            years=payload.years,
            mode=payload.mode,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

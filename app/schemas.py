from pydantic import BaseModel, Field
from typing import Literal


class CustomersFeatures(BaseModel):
    age: int = Field(ge=18, le=100)
    job: str
    marital: str
    education: str
    balance: float
    housing: Literal["yes", "no"]
    loan: Literal["yes", "no"]
    campaign: int = Field(ge=1)
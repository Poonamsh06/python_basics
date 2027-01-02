from typing import Optional
from pydantic import BaseModel, Field
import re


class Employee(BaseModel):
    id : int
    name : str = Field(
        ..., #required field
        min_length= 3,
        max_length= 50,
        description= "Employee name",
        examples="Poonam Sharma"
    ),
    salary : float = Field(
        ...,
        ge = 10000,
        le= 1000000,
        description= "Annual Salary"
    ),
    department : Optional[str] = "General",
    email = str =r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",
    phone :str = r"^[6-9]\d[9]$"
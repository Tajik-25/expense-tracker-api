from pydantic import BaseModel
from typing import Optional
class User(BaseModel):
    email:str
    password:str
class Expense(BaseModel):
    title:str
    amount:int
    category:str
class UpdateExpense(BaseModel):
    amount:Optional[int]=None
    
from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
from database import engine,Base,get_db
from models import Users,Expenses
from schemas import User,Expense,UpdateExpense
from auth import verify_password,hash_password,create_access_token,get_current_user
from fastapi.security import OAuth2PasswordRequestForm
app = FastAPI()
Base.metadata.create_all(bind=engine)
@app.post("/register",status_code=201)
def register_user(user:User,db:Session=Depends(get_db)):
    hashed_password = hash_password(user.password)
    user_data = Users(
        email = user.email,
        hashed_password = hashed_password
    )
    db.add(user_data)
    db.commit()
    db.refresh(user_data)
    return user_data
@app.post("/login",status_code=201)
def user_login(form_data:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    user = db.query(Users).filter(Users.email == form_data.username).first()
    if not user:
        raise HTTPException(status_code=404,detail="user not found")
    valid = verify_password(form_data.password,user.hashed_password)
    if not valid:
        raise HTTPException(status_code=404,detail="password not valid")
    token = create_access_token({"sub":user.email})
    return {"access_token":token,"token_type":"bearer"}
@app.post("/expenses",status_code=201)
def create_expenses(expense:Expense,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    expense_data = Expenses(
        title = expense.title,
        amount = expense.amount,
        category = expense.category,
        owner_id = current_user.id

    )
    db.add(expense_data)
    db.commit()
    db.refresh(expense_data)
    return expense_data
@app.get("/expenses/{expense_id}")
def get_expense(expense_id:int,current_user=Depends(get_current_user),db:Session=Depends(get_db)):
    expense = db.query(Expenses).filter(Expenses.id == expense_id,Expenses.owner_id == current_user.id).first()
    if not expense:
        raise HTTPException(status_code=404,detail="expense not found")
    return expense
@app.put("/expenses/{expense_id}")
def update_expenses(expense_id:int,update:UpdateExpense,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    expense = db.query(Expenses).filter(Expenses.id == expense_id,Expenses.owner_id == current_user.id).first()
    if not expense:
        raise HTTPException(status_code=404,detail="expense not found")
    if update.amount is not None:
        expense.amount = update.amount
    db.commit()
    db.refresh(expense)
    return expense
@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id:int,db:Session=Depends(get_db),current_user = Depends(get_current_user)):
    expense = db.query(Expenses).filter(Expenses.id == expense_id,Expenses.owner_id == current_user.id).first()
    if not expense:
        raise HTTPException(status_code=404,detail="expense not found")
    db.delete(expense)
    db.commit()
    return {"success":"deleted expense"}
    
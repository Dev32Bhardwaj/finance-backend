from fastapi import FastAPI, Depends
from fastapi.security import OAuth2PasswordRequestForm
from app.routers import users, records, dashboard
from app.database import Base, engine, SessionLocal
from app.auth import login_for_access_token

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Finance Dashboard Backend")

app.include_router(users.router)
app.include_router(records.router)
app.include_router(dashboard.router)


@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    db = SessionLocal()
    return login_for_access_token(form_data, db=db)

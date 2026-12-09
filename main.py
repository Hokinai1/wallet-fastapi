from fastapi import FastAPI
from routers.custom import router as custom_router
from routers.account import router as account_router
from dependencies.database import initialize_database
from services.exchange import call_exchange_api


from fastapi import Request
from fastapi.templating import Jinja2Templates
from pathlib import Path


from auth.user import get_current_user
from models.custom import CustomUser
from fastapi import Depends

from routers.transaction import router as transaction_router

templates = Jinja2Templates(directory="templates")
initialize_database()

app = FastAPI()

app.include_router(custom_router)
app.include_router(account_router)
app.include_router(transaction_router)


@app.get("/")
def read_root(request: Request):
    return templates.TemplateResponse(
    request=request,
    name="index.html",
    context={}
)
@app.get("/dashboard")
def dashboard(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={}
    )


@app.get("/exchange/{currency}")
def get_exchange(currency: str):
    data = call_exchange_api(currency)

    return {"message": "success", "data": data}
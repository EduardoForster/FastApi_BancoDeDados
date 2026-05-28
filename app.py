from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from models import TransactionCreate, AccountCreate, TransactionResponse, AccountResponse
from auth import create_access_token, authenticate_user, get_current_user
from database import get_account_by_owner, get_account_by_id, create_account, create_transaction, get_statement

app = FastAPI(
    title="API Bancária Assíncrona",
    description="API RESTful em FastAPI para gerenciar contas correntes, transações e extratos com JWT.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/register", response_model=AccountResponse, status_code=status.HTTP_201_CREATED)
async def register_account(payload: AccountCreate):
    existing = get_account_by_owner(payload.owner_name)
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Conta já existe")
    account = create_account(payload.owner_name, payload.password)
    return account

@app.post("/token")
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    account = authenticate_user(form_data.username, form_data.password)
    if not account:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuário ou senha inválidos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(data={"sub": account.owner_name})
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/accounts/{account_id}/transactions", response_model=TransactionResponse, status_code=status.HTTP_201_CREATED)
async def add_transaction(
    account_id: str,
    payload: TransactionCreate,
    current_account=Depends(get_current_user),
):
    account = get_account_by_id(account_id)
    if not account or account.id != current_account.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Conta não encontrada")

    try:
        transaction = create_transaction(account, payload)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))
    return transaction

@app.get("/accounts/{account_id}/statement", response_model=list[TransactionResponse])
async def account_statement(account_id: str, current_account=Depends(get_current_user)):
    account = get_account_by_id(account_id)
    if not account or account.id != current_account.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Conta não encontrada")

    return get_statement(account)

@app.get("/accounts/me", response_model=AccountResponse)
async def read_current_account(current_account=Depends(get_current_user)):
    return current_account.to_response()

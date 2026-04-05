from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict
import time
import random
import csv

app = FastAPI()


# modelo para login 👀
class LoginRequest(BaseModel):
    username: str
    password: str


class TransferRequest(BaseModel):
    username: str
    token: str
    account_id: int
    amount: int


def load_users():
    users = {}
    with open("data/fake_users.csv") as f:
        reader = csv.DictReader(f)
        for row in reader:
            users[row["username"]] = row["password"]
    return users


def load_accounts():
    accounts = {}

    with open("data/accounts.csv") as f:
        reader = csv.DictReader(f)
        for row in reader:
            username = row["username"]

            account = {"id": int(row["account_id"]), "balance": int(row["balance"])}

            if username not in accounts:
                accounts[username] = []

            accounts[username].append(account)

    return accounts


fake_accounts = load_accounts()
fake_users: Dict[str, str] = load_users()


@app.post("/login")
def login(data: LoginRequest):
    time.sleep(random.uniform(0.1, 0.3))

    if fake_users.get(data.username) == data.password:
        return {"token": f"token-{data.username}"}

    raise HTTPException(status_code=401, detail="Invalid credentials")


@app.get("/accounts")
def get_accounts(username: str, token: str):
    time.sleep(random.uniform(0.1, 0.4))

    if token != f"token-{username}":
        raise HTTPException(status_code=403, detail="Unauthorized")

    return {"accounts": fake_accounts.get(username, [])}


@app.post("/transfer")
def transfer(data: TransferRequest):
    time.sleep(random.uniform(0.2, 0.5))  # simula latencia

    # validar token
    if data.token != f"token-{data.username}":
        raise HTTPException(status_code=403, detail="Unauthorized")

    # validar monto
    if data.amount <= 0:
        raise HTTPException(status_code=400, detail="Invalid amount")

    user_accounts = fake_accounts.get(data.username, [])

    # buscar cuenta
    for acc in user_accounts:
        if acc["id"] == data.account_id:

            # validar saldo
            if acc["balance"] < data.amount:
                raise HTTPException(status_code=400, detail="Insufficient funds")

            # actualizar saldo
            acc["balance"] -= data.amount

            return {
                "status": "success",
                "new_balance": acc["balance"]
            }

    # si no encontró la cuenta
    raise HTTPException(status_code=404, detail="Account not found")

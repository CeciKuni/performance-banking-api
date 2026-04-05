from locust import HttpUser, task, between
import csv
import random

class BankingUser(HttpUser):
    wait_time = between(1, 2)

    def on_start(self):
        # leer usuarios
        with open("data/users.csv") as f:
            reader = list(csv.DictReader(f))
            user = random.choice(reader)

        self.username = user["username"]
        self.password = user["password"]

        response = self.client.post("/login", json={
            "username": self.username,
            "password": self.password
        })

        if response.status_code == 200:
            self.token = response.json().get("token")

            # 👇 obtener cuentas del user
            accounts_response = self.client.get(
                "/accounts",
                params={
                    "username": self.username,
                    "token": self.token
                }
            )

            if accounts_response.status_code == 200:
                self.accounts = accounts_response.json().get("accounts", [])
            else:
                self.accounts = []
        else:
            self.token = None
            self.accounts = []

    @task(2)
    def get_accounts(self):
        if self.token:
            self.client.get(
                "/accounts",
                params={
                    "username": self.username,
                    "token": self.token
                }
            )

    @task(1)
    def transfer(self):
        if self.token and self.accounts:

            account = random.choice(self.accounts)

            if random.random() < 0.7:
                amount = random.randint(10, 200)
            else:
                amount = random.randint(-200, -10)

            self.client.post("/transfer", json={
                "username": self.username,
                "token": self.token,
                "account_id": account["id"],
                "amount": amount
            })
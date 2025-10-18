deposit_account = {
"client_id": "C1025",
"balance": 5000.0,
"currency": "UAH",
"interest_rate": 0.08, # 8% річних
"is_active": True
}
# plus - Hараховані
plus = deposit_account["balance"]*deposit_account["interest_rate"]
print(f"1. Cумa нарахованих відсотків за рік: {plus}")
deposit_account["balance"] += plus
print(f"2. Оновлене значення ключа 'balance': {deposit_account["balance"]}")
deposit_account["last_update_type"] = "interest accrual" # 3
deposit_account["is_active"] = False # 4
print(f"5.{deposit_account}")
for key in deposit_account: print(f"{key}: {deposit_account[key]}")
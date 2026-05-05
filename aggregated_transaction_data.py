import os
import json
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root1234",
    database="phonepe_analysis"
)
cursor = conn.cursor()

base_path = r"C:\Users\karth\pulse\data\aggregated\transaction\country\india\state"

count = 0

for state in os.listdir(base_path):
    state_path = os.path.join(base_path, state)

    for year in os.listdir(state_path):
        year_path = os.path.join(state_path, year)

        for file in os.listdir(year_path):
            if file.endswith(".json"):
                quarter = file.replace(".json", "")
                file_path = os.path.join(year_path, file)

                with open(file_path, "r") as f:
                    data = json.load(f)

                    if data.get("data"):

                        for item in data["data"].get("transactionData", []):
                            txn_type = item["name"]
                            metrics = item["paymentInstruments"][0]

                            cursor.execute("""
                                INSERT INTO aggregated_transaction
                                (state, year, quarter, transaction_type, transaction_count, transaction_amount)
                                VALUES (%s, %s, %s, %s, %s, %s)
                            """, (
                                state,
                                int(year),
                                int(quarter),
                                txn_type,
                                metrics["count"],
                                metrics["amount"]
                            ))

                            count += 1

conn.commit()
cursor.close()
conn.close()

print(f" Inserted {count} rows!")
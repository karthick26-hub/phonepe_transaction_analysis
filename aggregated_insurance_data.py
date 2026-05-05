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

base_path = r"C:\Users\karth\pulse\data\aggregated\insurance\country\india\state"

row_count = 0
file_count = 0

for state in os.listdir(base_path):
    state_path = os.path.join(base_path, state)

    for year in os.listdir(state_path):
        year_path = os.path.join(state_path, year)

        for file in os.listdir(year_path):
            if file.endswith(".json"):
                file_count += 1   # ✅ count files properly

                quarter = file.replace(".json", "")
                file_path = os.path.join(year_path, file)

                with open(file_path, "r") as f:
                    data = json.load(f)

                    if data.get("data"):
                        transactions = data["data"].get("transactionData", [])

                        for item in transactions:
                            ins_type = item["name"]

                            # ⚠️ Safe access
                            if item.get("paymentInstruments"):
                                metrics = item["paymentInstruments"][0]

                                cursor.execute("""
                                    INSERT INTO aggregated_insurance
                                    (state, year, quarter, insurance_type, policy_count, premium_amount)
                                    VALUES (%s, %s, %s, %s, %s, %s)
                                """, (
                                    state,
                                    int(year),
                                    int(quarter),
                                    ins_type,
                                    metrics.get("count", 0),
                                    metrics.get("amount", 0)
                                ))

                                row_count += 1   # ✅ count rows inserted

conn.commit()
cursor.close()
conn.close()

print(f" Total files read: {file_count}")
print(f" Total rows inserted: {row_count}")
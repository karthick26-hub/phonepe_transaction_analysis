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

base_path = r"C:\Users\karth\pulse\data\top\transaction\country\india\state"

district_count = 0
pincode_count = 0
file_count = 0

for state in os.listdir(base_path):
    state_path = os.path.join(base_path, state)

    for year in os.listdir(state_path):
        year_path = os.path.join(state_path, year)

        for file in os.listdir(year_path):
            if file.endswith(".json"):
                file_count += 1

                quarter = file.replace(".json", "")
                file_path = os.path.join(year_path, file)

                with open(file_path, "r") as f:
                    data = json.load(f)

                    if data.get("data"):

                        # 🔹 District data
                        districts = data["data"].get("districts") or []
                        for d in districts:
                            metric = d.get("metric", {})

                            cursor.execute("""
                                INSERT INTO top_transaction_district
                                (state, district, year, quarter, transaction_count, transaction_amount)
                                VALUES (%s, %s, %s, %s, %s, %s)
                            """, (
                                state,
                                d.get("entityName"),
                                int(year),
                                int(quarter),
                                metric.get("count", 0),
                                metric.get("amount", 0)
                            ))

                            district_count += 1

                        # 🔹 Pincode data
                        pincodes = data["data"].get("pincodes") or []
                        for p in pincodes:
                            metric = p.get("metric", {})

                            cursor.execute("""
                                INSERT INTO top_transaction_pincode
                                (state, pincode, year, quarter, transaction_count, transaction_amount)
                                VALUES (%s, %s, %s, %s, %s, %s)
                            """, (
                                state,
                                p.get("entityName"),
                                int(year),
                                int(quarter),
                                metric.get("count", 0),
                                metric.get("amount", 0)
                            ))

                            pincode_count += 1

conn.commit()
cursor.close()
conn.close()

print(f" Total files read: {file_count}")
print(f" District rows inserted: {district_count}")
print(f" Pincode rows inserted: {pincode_count}")
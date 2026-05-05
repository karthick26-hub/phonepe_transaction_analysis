from itertools import count
import os
import json
import pandas as pd
import mysql.connector

#  MySQL connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root1234",
    database="phonepe_analysis"
)
cursor = conn.cursor()

data_list = []

#  Path to JSON folder
base_path = r"C:\Users\karth\pulse\data"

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

                    if "data" in data and data["data"]:
                        hover_list = data["data"].get("hoverDataList", [])

                        for item in hover_list:
                            data_list.append((
                                state,
                                item["name"],
                                int(year),
                                int(quarter),
                                item["metric"][0]["count"],
                                item["metric"][0]["amount"]
                            ))

#  Insert into MySQL
query = """
INSERT INTO transactions
(state, district, year, quarter, transaction_count, transaction_amount)
VALUES (%s, %s, %s, %s, %s, %s)
"""

cursor.executemany(query, data_list)

conn.commit()
cursor.close()
conn.close()

print(" Data successfully loaded")
print(f" Inserted {count} rows!")
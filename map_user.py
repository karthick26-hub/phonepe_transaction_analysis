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

base_path = r"C:\Users\karth\pulse\data\map\user\hover\country\india\state"

row_count = 0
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

                    if data.get("data") and "hoverData" in data["data"]:
                        hover_data = data["data"]["hoverData"] or {}

                        for district, values in hover_data.items():
                            cursor.execute("""
                                INSERT INTO map_user
                                (state, district, year, quarter, registered_users, app_opens)
                                VALUES (%s, %s, %s, %s, %s, %s)
                            """, (
                                state,
                                district,
                                int(year),
                                int(quarter),
                                values.get("registeredUsers", 0),
                                values.get("appOpens", 0)
                            ))

                            row_count += 1

conn.commit()
cursor.close()
conn.close()

print(f" Total files read: {file_count}")
print(f" Total rows inserted: {row_count}")
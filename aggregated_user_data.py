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

base_path = r"C:\Users\karth\pulse\data\aggregated\user\country\india\state"

row_count = 0
device_count = 0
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

                        #  Aggregated User
                        agg = data["data"].get("aggregated")

                        if agg:
                            cursor.execute("""
                                INSERT INTO aggregated_user
                                (state, year, quarter, registered_users, app_opens)
                                VALUES (%s, %s, %s, %s, %s)
                            """, (
                                state,
                                int(year),
                                int(quarter),
                                agg.get("registeredUsers", 0),
                                agg.get("appOpens", 0)
                            ))

                            row_count += 1

                        #  User Device Data
                            users_by_device = data["data"].get("usersByDevice") or []

                            for device in users_by_device:
                                cursor.execute("""
                                INSERT INTO user_device
                                (state, year, quarter, brand, user_count, percentage)
                                VALUES (%s, %s, %s, %s, %s, %s)
                                """, (
                                        state,
                                        int(year),
                                        int(quarter),
                                        device.get("brand"),
                                        device.get("count", 0),
                                        device.get("percentage", 0)
                                    ))

                            device_count += 1

conn.commit()
cursor.close()
conn.close()

print(f" Total files read: {file_count}")
print(f" Aggregated user rows inserted: {row_count}")
print(f" Device records inserted: {device_count}")
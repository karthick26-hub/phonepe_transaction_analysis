import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root1234",
        database="phonepe_analysis"
    )
    print("✅ Connected successfully!")
except Exception as e:
    print("❌ Error:", e)
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine

engine = create_engine("mysql+pymysql://root:root1234@localhost/phonepe_analysis")

# Load tables
agg_trans = pd.read_sql("SELECT * FROM aggregated_transaction", engine)
agg_user = pd.read_sql("SELECT * FROM aggregated_user", engine)
agg_ins = pd.read_sql("SELECT * FROM aggregated_insurance", engine)

user_device = pd.read_sql("SELECT * FROM user_device", engine)

map_trans = pd.read_sql("SELECT * FROM map_transaction", engine)
map_user = pd.read_sql("SELECT * FROM map_user", engine)
map_ins = pd.read_sql("SELECT * FROM map_insurance", engine)

top_trans = pd.read_sql("SELECT * FROM top_transaction_district", engine)
top_user = pd.read_sql("SELECT * FROM top_user_district", engine)
top_ins = pd.read_sql("SELECT * FROM top_insurance_district", engine)
# Fix datatypes
agg_trans['transaction_amount'] = pd.to_numeric(agg_trans['transaction_amount'], errors='coerce')
agg_user['registered_users'] = pd.to_numeric(agg_user['registered_users'], errors='coerce')
agg_ins['premium_amount'] = pd.to_numeric(agg_ins['premium_amount'], errors='coerce')

map_trans['transaction_amount'] = pd.to_numeric(map_trans['transaction_amount'], errors='coerce')
map_user['registered_users'] = pd.to_numeric(map_user['registered_users'], errors='coerce')
map_ins['premium_amount'] = pd.to_numeric(map_ins['premium_amount'], errors='coerce')

top_user['registered_users'] = pd.to_numeric(top_user['registered_users'], errors='coerce')
top_ins['premium_amount'] = pd.to_numeric(top_ins['premium_amount'], errors='coerce')
top_trans['transaction_amount'] = pd.to_numeric(top_trans['transaction_amount'], errors='coerce')

#case study 1 Decoding Transaction Dynamics on PhonePe
#chart 1 transaction trend over time 
trend = agg_trans.groupby(['year','quarter'])['transaction_amount'].sum().reset_index()
trend['period'] = trend['year'].astype(str) + "-Q" + trend['quarter'].astype(str)

plt.figure()
sns.lineplot(data=trend, x='period', y='transaction_amount', marker='o')
plt.title("Transaction Trend Over Time")
plt.xticks(rotation=45)
plt.show()

#chart 2 top 10 states by transaction amount
state_perf = agg_trans.groupby('state')['transaction_amount'].sum().sort_values(ascending=False)

plt.figure()
state_perf.head(10).plot(kind='bar')
plt.title("Top 10 States by Transaction Amount")
plt.xticks(rotation=45)
plt.show()

#chart 3 transaction category distribution
category = agg_trans.groupby('transaction_type')['transaction_amount'].sum()

plt.figure()
category.plot(kind='pie', autopct='%1.1f%%')
plt.title("Transaction Category Distribution")
plt.ylabel("")
plt.show()

#case study 2  Device Dominance and User Engagement Analysis
#chart 1 top device brands by users

device_usage = user_device.groupby('brand')['user_count'].sum().sort_values(ascending=False)
plt.figure()
device_usage.head(10).plot(kind='bar')
plt.title("Top Device Brands by Users")
plt.xticks(rotation=45)
plt.show()

#chart 2 top device share (pie chart)
plt.figure()
device_usage.head(5).plot(kind='pie', autopct='%1.1f%%')
plt.title("Top Device Share")
plt.ylabel("")
plt.show()

#case study 3 Insurance Penetration and Growth Potential Analysis
#chart 1 

ins_trend = agg_ins.groupby(['year','quarter'])['premium_amount'].sum().reset_index()
ins_trend['period'] = ins_trend['year'].astype(str) + "-Q" + ins_trend['quarter'].astype(str)

plt.figure()
sns.lineplot(data=ins_trend, x='period', y='premium_amount', marker='o')
plt.title("Insurance Growth Trend")
plt.xticks(rotation=45)
plt.show()

#chart 2 top 10 states by insurance premium
state_ins = agg_ins.groupby('state')['premium_amount'].sum().sort_values(ascending=False)

plt.figure()
state_ins.head(10).plot(kind='bar')
plt.title("Top 10 States by Insurance Premium")
plt.xticks(rotation=45)
plt.show()

#case study 4 Transaction Analysis Across States and Districts
#chart 1 
# 🔹 Load data
top_trans = pd.read_sql("SELECT * FROM top_transaction_district", engine)

# 🔍 Debug
print("Total rows:", len(top_trans))
print(top_trans.head())
print(top_trans.dtypes)

# 🔹 Convert datatype properly
top_trans['transaction_amount'] = pd.to_numeric(top_trans['transaction_amount'], errors='coerce')

# 🔹 Remove invalid rows
top_trans = top_trans.dropna(subset=['transaction_amount'])

print("After cleaning:", len(top_trans))

# 🔹 Group
top_districts = (
    top_trans.groupby('district')['transaction_amount']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("Top districts count:", len(top_districts))
print(top_districts.head())

# 🔹 Plot safely
if top_districts.empty:
    print("⚠️ No valid data to plot — check transaction_amount column")
else:
    plt.figure()
    top_districts.plot(kind='bar')
    plt.title("Top 10 Districts by Transaction Amount")
    plt.xticks(rotation=45)
    plt.show()

print(top_trans['district'].unique()[:10])

#case study 5 Insurance Transactions Analysis
#chart 1

top_ins = top_ins.dropna(subset=['premium_amount', 'state'])

top_states = (
    top_ins.groupby('state')['premium_amount']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("Top states count:", len(top_states))

if top_states.empty:
    print("⚠️ No data to plot")
else:
    plt.figure()
    top_states.plot(kind='bar')
    plt.title("Top 10 States by Insurance Premium")
    plt.xticks(rotation=45)
    plt.show()
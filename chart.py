import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# case study 1  Decoding Transaction Dynamics on PhonePe
# 🔹 1. Trend Chart
def plot_trend(df):
    trend_df = df.groupby(['year', 'quarter'])['transaction_amount'].sum().reset_index()
    trend_df['period'] = trend_df['year'].astype(str) + "-Q" + trend_df['quarter'].astype(str)

    plt.figure()
    sns.lineplot(data=trend_df, x='period', y='transaction_amount', marker='o')
    plt.xticks(rotation=45)
    plt.title("Transaction Trend Over Time")
    plt.show()

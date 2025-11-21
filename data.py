import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("Coffe_sales.csv")
print(df.head())

print("\nColumns of dataset:")
print(df.columns)

print("\nThe set of dataframe:")
print(df.info())

print("\nThe shape of dataframe:")
print(df.shape)

print("\nTotal MIssing Value:")
print(df.isna().sum())


product_sales=df.groupby("hour_of_day")["money"].sum()
print(product_sales)
product_sales.plot(kind="bar")
plt.title("Total sales by product")
plt.xlabel("hour_of_day")
plt.ylabel("money")
plt.show()
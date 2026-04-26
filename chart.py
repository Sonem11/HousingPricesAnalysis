import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("housing.csv")

# Price chart
plt.bar(df["City"], df["Price"])
plt.xlabel("City")
plt.ylabel("Price (€)")
plt.title("Housing Prices per City")
plt.show()

# Size chart
plt.bar(df["City"], df["SquareMeters"])
plt.xlabel("City")
plt.ylabel("Square Meters")
plt.title("Housing Size per City")
plt.show()

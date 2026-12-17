import pandas as pd

# Charger les données de ventes
sales = pd.read_csv("data/sales_data.csv")

# Calculer le chiffre d'affaires
sales["Chiffre_affaires"] = sales["Quantity"] * sales["Unit_Price"]

# Calculer le coût des marchandises
sales["Cout_marchandises"] = sales["Quantity"] * sales["Unit_Cost"]

# Calculer la marge brute
sales["Marge_brute"] = sales["Chiffre_affaires"] - sales["Cout_marchandises"]

# Afficher les résultats
print(sales.head())
print("Chiffre d'affaires total :", sales["Chiffre_affaires"].sum())

import pandas as pd

# Charger le fichier CSV
df = pd.read_csv("day.csv")

# Trier les jours par nombre de locations décroissant
top_days = df.sort_values(by="cnt", ascending=False).head(10)

# Afficher les dates et le nombre de locations
print("📅 Jours avec le plus grand nombre de locations :")
print(top_days[["dteday", "cnt"]])

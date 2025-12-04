import matplotlib.pyplot as plt
import pandas as pd

data=pd.read_csv("archive.csv/country_wise_latest.csv", encoding="ISO-8859-1")
data_death=data["Deaths"]

total=data.groupby("Country/Region").agg({
    "Confirmed":"max",
    "Deaths":"max",
    "Recovered":"max"
}).sort_values("Confirmed",ascending=False)

death_percentage=(total["Deaths"]/total["Confirmed"])*100


top50=data.groupby("Country/Region")["Confirmed"].max().sort_values(ascending=False).head(50)

plt.figure(figsize=(10,8))
top50.plot(kind="barh",color="skyblue")

plt.title("En Fazla Vaka Sayısına Sahip 50 Eyalet")
plt.xlabel("Eyalet/Bölge")
plt.ylabel("Toplam Vaka Sayısı")
plt.tight_layout()
plt.show()

import pandas as pd

data = pd.read_csv("Carbon_(CO2)_Emissions_by_Country.csv")

#Keep only data from 2019 onwards
data["Date"] = pd.to_datetime(data["Date"], dayfirst=True)
data = data[data["Date"].dt.year >= 2019]

#Delete empty cells
data = data.dropna()

#Organise Data By Carbon Emissions
data = data.sort_values("Kilotons of Co2", ascending=False)

#Delete "Metric Tons Per Capita" Column
del data['Metric Tons Per Capita']


data.to_csv("data.csv")

#Create A file for the top 10 (Makes displaying the data easier)
top10 = pd.read_csv("Carbon_(CO2)_Emissions_by_Country.csv")

t = 181
top10 = data.drop(data.tail(t).index,
                  inplace = True)
data.to_csv("top10.csv")

print(data)

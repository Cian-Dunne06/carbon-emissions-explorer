import pandas as pd

data = pd.read_csv("Carbon_(CO2)_Emissions_by_Country.csv")

#Organise Data By Date
data = data.sort_values("Date", ascending=False)

#Delete Data From Before "2017"
n = 5106
data.drop(data.tail(n).index,
                 inplace = True)

#Delete All Data From Before "2019"
l = 380
data.drop(data.tail(l).index,
                 inplace = True)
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

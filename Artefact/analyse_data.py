#Analysing Data
#Cian Dunne

import pandas as pd
import pygal
data = pd.read_csv("data.csv")
top10 = pd.read_csv("top10.csv")
#----------------------------------------------------------------------
#Create and name barchart
bar_chart = pygal.Bar(width=1000, height= 200)
bar_chart.title = 'Kilotons of Co2 by Country'

#Add values to barchart
for _, row in top10.iterrows():
    bar_chart.add(row["Country"], row ["Kilotons of Co2"])


#Send barchart to file for viewing
bar_chart.render_to_file("Barchart.svg")

#----------------------------------------------------------------------
#Create and name piechart
pie_chart = pygal.Pie()
pie_chart.title = 'Share of CO2 Emissions (All Countries)'

#Add values to chart
chart = dict(zip(data['Country'], data['Kilotons of Co2']))
for country, co2 in chart.items():
    pie_chart.add(country, co2)
#Send to file for viewing
pie_chart.render_to_file("Piechart.svg")

#----------------------------------------------------------------------
#Create piechart for top 10
pie_top10 = pygal.Pie()
pie_top10.title = "Share of CO2 Emissions (Top 10)"

pie = dict(zip(top10['Country'], top10['Kilotons of Co2']))
for country, co2 in pie.items():
    pie_top10.add(country, co2)
    
pie_top10.render_to_file("Top 10 Pie Chart.svg")
#----------------------------------------------------------------------
#Turning Kilotons of Co2 column into a list
emissions = data["Kilotons of Co2"].tolist()
#----------------------------------------------------------------------
#Finding mean and median of data
def find_mean(values):
    s = sum(values)
    l = len(values)
    mean = s / l
    return mean
mean_kilotons = find_mean(emissions)

print(f"The average Kilotons of Co2 is: {mean_kilotons:,.2f}")

median_kilotons = data['Kilotons of Co2'].median()
print(f"The median kilotons is: {median_kilotons:,.2f}")

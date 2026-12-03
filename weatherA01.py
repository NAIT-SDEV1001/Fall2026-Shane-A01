

#Read all the weather rows and display the first 5
import pandas as pd
#create the df (read from file)
weather = pd.read_csv('data/weather.csv')
#display top 5
weather.head()



import matplotlib.pyplot as plt
#temperature over time
weather.plot(kind = 'line', x='Date', y='Temperature', title = 'Temperature Over Time', marker = 's',ylabel = 'Temperature',legend = False)
plt.show()


# 1	Which days had a temperature below 10°C? Display the matching rows.	
# Use the same filtering pattern as the grades-below-80 exercise.
cool_days = weather[weather['Temperature'] < 10]
print(cool_days)


# 2	How many days were dry?	Filter first, then use .shape[0].
dry_days = weather[weather['Precipitation'] == 0]
print(dry_days.shape[0])


# 3	Which days were both dry and below 10°C?	
# Put each condition in parentheses and join them with &.
cool_dry_days = weather[(weather['Precipitation'] == 0)  &  (weather['Temperature'] < 10)]
print(cool_dry_days)


# 4	Which two days were the windiest? Display both rows, with the windiest day first.	
# Sort by Wind using ascending=False, then use .head(2).
top_wind_days = weather.sort_values(by='Wind', ascending=False).head(2)
print(top_wind_days)





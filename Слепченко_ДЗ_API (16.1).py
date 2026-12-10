import csv
from datetime import datetime

from matplotlib import pyplot as plt

filename = 'sitka_weather_07-2018_simple.csv' #загружаем данные

dates, prcps = [], [] #списки для дат и осадков

with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    #ищу столбцы по заголовку, а не по жёстким индексам
    date_index = header_row.index('DATE')
    prcp_index = header_row.index('PRCP')

    for row in reader:
        current_date = datetime.strptime(row[date_index], '%Y-%m-%d')
        #проверка ошибок: пропускаем дни без данных об осадках
        try:
            prcp = float(row[prcp_index])
        except ValueError:
            print(f"Missing data for {current_date}")
        else:
            dates.append(current_date)
            prcps.append(prcp)

#наносим данные на диаграмму
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.bar(dates, prcps, color='blue', alpha=0.6)

#форматирование диаграммы
plt.title("Daily precipitation, July 2018\nSitka, AK", fontsize=20)
plt.xlabel('', fontsize=16)
fig.autofmt_xdate()
plt.ylabel("Precipitation (inches)", fontsize=16)
plt.tick_params(axis='both', which='major', labelsize=16)

plt.show()

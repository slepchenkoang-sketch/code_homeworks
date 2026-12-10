import json

from plotly.graph_objs import Layout
from plotly import offline

filename = 'eq_data_30_day_m1.json' #загружаем данные (файл лежит рядом со скриптом)

with open(filename) as f:
    all_eq_data = json.load(f)

#упражнение 16.7: получаю заголовок из метаданных для автоматизации
map_title = all_eq_data['metadata']['title']

#получаю список землетрясений
all_eq_dicts = all_eq_data['features']

mags, lons, lats, hover_texts = [], [], [], [] #списки для хранения данных

#упражнение 16.6: рефакторинг, без временных переменных
for eq_dict in all_eq_dicts:
    mags.append(eq_dict['properties']['mag'])
    lons.append(eq_dict['geometry']['coordinates'][0])
    lats.append(eq_dict['geometry']['coordinates'][1])
    hover_texts.append(eq_dict['properties']['title'])

#наносим данные на карту
data = [{
    'type': 'scattergeo',
    'lon': lons,
    'lat': lats,
    'text': hover_texts,
    'marker': {
        'size': [5 * mag for mag in mags],  # размер маркера зависит от магнитуды
        'color': mags,                      # цвет тоже зависит от магнитуды
        'colorscale': 'Viridis',
        'reversescale': True,               # тёмный цвет - самые сильные землетрясения
        'colorbar': {'title': 'Magnitude'},
    },
}]

my_layout = Layout(title=map_title) #автоматический заголовок

#карта
fig = {'data': data, 'layout': my_layout}
offline.plot(fig, filename='global_earthquakes.html')

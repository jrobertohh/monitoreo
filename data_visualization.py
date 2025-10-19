# data_visualization.py
from bokeh.io import curdoc
from bokeh.models import ColumnDataSource, Row, Div
from bokeh.plotting import figure
from bokeh.layouts import column
import pandas as pd
import numpy as np

N_ROLLING_WINDOW = 100  # ajusta esto a cuántos puntos quieres mostrar a la vez

hosts = ['8.8.8.8', '127.0.0.1']  # Lista de hosts a los que hacer ping

source_dict = {}
for host in hosts:
    source_dict[host] = ColumnDataSource(data=dict(timestamp=[], responsive_ping=[], nonresponsive_ping=[]))

def update():
    data = pd.read_csv('pings.csv')
    data['timestamp'] = pd.to_datetime(data['timestamp'])

    # Divide los datos por host
    data_dict = {host: data[data['host'] == host] for host in hosts}

    for host in hosts:
        host_data = data_dict[host]

        host_data['responsive_ping'] = host_data['ping'].where(host_data['ping'].notna(), np.inf)
        host_data['nonresponsive_ping'] = host_data['ping'].where(host_data['ping'].isna(), np.inf)

        new_data = dict(
            timestamp=[host_data['timestamp'].iloc[-1]],
            responsive_ping=[host_data['responsive_ping'].iloc[-1]],
            nonresponsive_ping=[host_data['nonresponsive_ping'].iloc[-1]]
        )
        source_dict[host].stream(new_data, N_ROLLING_WINDOW)

figures = []
for host in hosts:
    p = figure(title=f"Ping times for {host}", x_axis_label='Time', y_axis_label='Ping (ms)', x_axis_type='datetime',
               title_location="above", width=500, height=400)
    p.title.text_font_size = '20pt'
    p.line(x='timestamp', y='responsive_ping', source=source_dict[host], line_width=2, color='green')
    p.line(x='timestamp', y='nonresponsive_ping', source=source_dict[host], line_width=2, color='red')
    figures.append(p)

# Título del dashboard, ahora en una tabla HTML para poder centrarlo
title = Div(text="<table style='width:100%'><tr><td style='text-align:center'><h1>Monitoreo de Servidores UNLA</h1></td></tr></table>")

# Creamos una fila con todas las figuras y añadimos el título en la parte superior
layout = column(title, Row(*figures))

curdoc().add_root(layout)
curdoc().add_periodic_callback(update, 1000)
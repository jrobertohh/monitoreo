import csv
import os
from datetime import datetime
import pandas as pd

# Verifica si el archivo CSV existe
if os.path.isfile('pings.csv'):
    # Si existe, lee el archivo CSV en un DataFrame
    data = pd.read_csv('pings.csv')

    # Imprime las primeras líneas del DataFrame
    print(data.head())


def write_ping(host, ping):
    file_exists = os.path.isfile('pings.csv')
    with open('pings.csv', 'a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(['timestamp', 'host', 'ping'])  # Escribe los nombres de las columnas solo si el archivo no existe.
        writer.writerow([datetime.now(), host, ping])

    print(f"Wrote ping data for {host}: {ping}")
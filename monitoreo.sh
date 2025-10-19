#!/bin/bash

# Inicia main.py en segundo plano
python main.py &

# Inicia bokeh serve en segundo plano
bokeh serve --show data_visualization.py &

# Cuando recibes una señal de interrupción (Ctrl+C), mata ambos procesos
trap "pkill -f 'python main.py'; pkill -f 'bokeh serve --show data_visualization.py'" INT

# Espera a que ambos procesos terminen
wait


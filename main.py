import threading
import time
from bokeh.command.subcommands.serve import Serve
from bokeh.command.bootstrap import main as bokeh_main

from ping_service import get_ping
from data_storage import write_ping

hosts = ['8.8.8.8', '127.0.0.1']  # Lista de hosts a los que hacer ping


def collect_data():
    while True:
        for host in hosts:
            ping_result = get_ping(host)
            write_ping(host, ping_result)
        time.sleep(1)


data_thread = threading.Thread(target=collect_data)
data_thread.start()

serve_cmd = Serve(args=["data_visualization.py"])
bokeh_main([serve_cmd])

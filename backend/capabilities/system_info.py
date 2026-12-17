import psutil
def get_battery_status():
    return str(psutil.sensors_battery().percent)
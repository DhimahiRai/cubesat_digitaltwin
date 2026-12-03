
import random
from datetime import datetime

def get_sensor_data():
    data = {
        "temperature": round(random.uniform(25, 35), 1),
        "humidity": round(random.uniform(45, 75), 1),
        "light": random.randint(200, 900),
        "distance": round(random.uniform(10, 50), 1),
        "timestamp": datetime.now().strftime("%H:%M:%S")
    }

    return data

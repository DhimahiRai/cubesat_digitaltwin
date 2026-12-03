
import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_autorefresh import st_autorefresh
from simulator import get_sensor_data

# Page setup
st.set_page_config(
    page_title="CubeSat Digital Twin",
    page_icon="🛰️",
    layout="wide"
)

# Refresh every 2 seconds
st_autorefresh(interval=2000, key="refresh")

# Dashboard heading
st.title("CUBESAT DIGITAL TWIN")
st.caption("INTERNAL ELECTRONICS MONITORING SYSTEM")

st.divider()

# Get simulated sensor readings
data = get_sensor_data()

# Store readings in session history
if "history" not in st.session_state:
    st.session_state.history = []

st.session_state.history.append(data.copy())
st.session_state.history = st.session_state.history[-30:]

history_df = pd.DataFrame(st.session_state.history)

# System status
temperature_limit = 40

if data["temperature"] >= temperature_limit:
    st.error("SYSTEM WARNING: Temperature above threshold")
else:
    st.success("SYSTEM STATUS: NORMAL")

# Sensor readings
st.subheader("Live Sensor Readings")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Temperature", f'{data["temperature"]} °C')
c2.metric("Humidity", f'{data["humidity"]} %')
c3.metric("Light Level", data["light"])
c4.metric("Distance", f'{data["distance"]} cm')

st.divider()

# Virtual internal layout
st.subheader("Virtual Internal Components")
st.caption("Representation of the physical prototype's electronic subsystem")

left, middle, right = st.columns(3)

with left:
    st.info("**DHT11**\n\nTemperature and humidity sensor\n\n"
            f"Temperature: {data['temperature']} °C\n\n"
            f"Humidity: {data['humidity']} %")

with middle:
    st.warning("**Arduino Uno R3**\n\n"
               "Main controller\n\n"
               "Processes sensor readings")

with right:
    st.info("**LDR**\n\nLight sensor\n\n"
            f"Raw reading: {data['light']}")

c4, c5 = st.columns(2)

with c4:
    st.info("**HC-SR04**\n\nDistance sensor\n\n"
            f"Distance: {data['distance']} cm")

with c5:
    st.info("**LCD Display**\n\n"
            "Displays sensor readings\n\n"
            f"Temperature: {data['temperature']} °C")

st.divider()

# Sensor graphs
st.subheader("Sensor History")

if len(history_df) > 1:
    temperature_chart = px.line(
        history_df,
        x="timestamp",
        y="temperature",
        title="Temperature History",
        markers=True
    )
    st.plotly_chart(temperature_chart, use_container_width=True)

    light_chart = px.line(
        history_df,
        x="timestamp",
        y="light",
        title="Light Sensor History",
        markers=True
    )
    st.plotly_chart(light_chart, use_container_width=True)

else:
    st.write("Collecting sensor readings...")

st.divider()

st.caption(f"Last updated: {data['timestamp']}")
st.caption("DATA SOURCE: SIMULATION MODE")

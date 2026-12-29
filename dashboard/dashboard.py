import sqlite3
import pandas as pd
from datetime import datetime
import streamlit as st
import psutil
import time

from app.alerts import generate_alerts
from pathlib import Path
from streamlit_autorefresh import st_autorefresh

# Main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Existing database location
DB_PATH = BASE_DIR / "system_health.db"

# Page configuration
st.set_page_config(
    page_title="System Health Monitor",
    page_icon="💻",
    layout="wide"
)

# Automatically refresh every 5 seconds
st_autorefresh(
    interval=5000,
    key="system_monitor_refresh"
)


# Dashboard title
st.title("💻 System Health Monitoring Dashboard")

st.write("Monitor your computer's CPU, RAM and Disk usage.")


# Function to get system readings
def get_system_data():

    cpu = psutil.cpu_percent(interval=1)

    ram = psutil.virtual_memory().percent

    disk = psutil.disk_usage("C:\\").percent

    return cpu, ram, disk

def save_reading(cpu, ram, disk):

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO system_logs
        (timestamp, cpu_usage, ram_usage, disk_usage)
        VALUES (?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        cpu,
        ram,
        disk
    ))

    connection.commit()

    connection.close()


# Get current readings
cpu, ram, disk = get_system_data()
save_reading(cpu, ram, disk)


# Generate alerts
alerts = generate_alerts(cpu, ram, disk)


# Display metrics
st.subheader("Current System Usage")

col1, col2, col3 = st.columns(3)


with col1:

    st.metric("CPU Usage", f"{cpu}%")

    st.progress(min(int(cpu), 100))


with col2:

    st.metric("RAM Usage", f"{ram}%")

    st.progress(min(int(ram), 100))


with col3:

    st.metric("Disk Usage", f"{disk}%")

    st.progress(min(int(disk), 100))


# Display resource statuses
st.subheader("Resource Health Status")


for alert in alerts:

    resource = alert["resource"]

    usage = alert["usage"]

    status = alert["status"]

    if status == "Critical":

        st.error(f"{resource}: {usage}% - Critical")

    elif status == "Warning":

        st.warning(f"{resource}: {usage}% - Warning")

    else:

        st.success(f"{resource}: {usage}% - Normal")


# Refresh button
if st.button("Refresh System Data"):

    st.rerun()


st.caption("System Health Monitoring Project | Python + Streamlit")

# Historical monitoring charts
st.subheader("Historical System Usage")

connection = sqlite3.connect(DB_PATH)

history = pd.read_sql_query("""
    SELECT timestamp, cpu_usage, ram_usage, disk_usage
    FROM system_logs
    ORDER BY id ASC
""", connection)

connection.close()


if not history.empty:

    history = history.tail(50)

    history = history.set_index("timestamp")

    st.line_chart(
        history[["cpu_usage", "ram_usage", "disk_usage"]]
    )

else:

    st.info("No historical monitoring data available.")
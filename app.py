import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="ML Output Dashboard", layout="wide")
st.title("📊 Cloud Resource Utilization Dashboard")

# Load CSV
df = pd.read_csv("output.csv")

# Show data
st.subheader("Dataset Preview")
st.dataframe(df)

# App selection
apps = df["Unique App Name"].dropna().unique().tolist()
selected_app = st.selectbox("Select Application", apps)

# Filter data for selected app
app_data = df[df["Unique App Name"] == selected_app].iloc[0]

# Month list
months = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "Sepember", "October", "November"
]

# Extract values
avg_cpu = []
max_cpu = []
avg_mem = []
max_mem = []

for month in months:
    avg_cpu.append(app_data[f"{month} - AvgCPU Utilization (%)"])
    max_cpu.append(app_data[f"{month} - MaxCPU Utilization (%)"])
    avg_mem.append(app_data[f"{month} - AvgMem Utilization (%)"])
    max_mem.append(app_data[f"{month} - MaxMem Utilization (%)"])

# -------------------------------
# CPU Utilization Chart
st.subheader(f"CPU Utilization (%) - {selected_app}")
fig1, ax1 = plt.subplots()
ax1.plot(months, avg_cpu, label="Avg CPU")
ax1.plot(months, max_cpu, label="Max CPU")
ax1.set_xlabel("Month")
ax1.set_ylabel("CPU Utilization (%)")
ax1.legend()
st.pyplot(fig1)

# -------------------------------
# Memory Utilization Chart
st.subheader(f"Memory Utilization (%) - {selected_app}")
fig2, ax2 = plt.subplots()
ax2.plot(months, avg_mem, label="Avg Memory")
ax2.plot(months, max_mem, label="Max Memory")
ax2.set_xlabel("Month")
ax2.set_ylabel("Memory Utilization (%)")
ax2.legend()
st.pyplot(fig2)

# -------------------------------
# Cost & SKU Info
st.subheader("SKU & Cost Details")
st.write(f"**Pricing Model:** {app_data['Pricing Model']}")
st.write(f"**Current SKU:** {app_data['SKU Name']}")
st.write(f"**vCPU:** {app_data['vCPU']}")
st.write(f"**RAM:** {app_data['RAM (GB)']} GB")
st.write(f"**Monthly Cost (USD):** ${app_data['Monthly Cost (USD)']}")

# -------------------------------
# Recommendations
st.subheader("ML Recommendations")
st.write(f"**Recommended SKU 1:** {app_data['recommended_sku1']}")
st.write(f"**Recommended SKU 2:** {app_data['recommended_sku2']}")
st.write(f"**Recommended SKU 3:** {app_data['recommended_sku3']}")

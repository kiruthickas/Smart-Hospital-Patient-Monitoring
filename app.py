# Import the Streamlit library for creating the web application
import streamlit as st

# Import the Pandas library for reading and handling CSV files
import pandas as pd


# Set the title of the browser tab and use a wide page layout
st.set_page_config(
    page_title="Smart Hospital Patient Monitoring",
    layout="wide"
)


# Display the main title of the dashboard
st.title("🏥 Smart Hospital Patient Monitoring System")


# Read the patient data from the CSV file
df = pd.read_csv("patient_data.csv")


# Get the last (latest) row from the dataset
# This represents the most recent patient readings
latest = df.iloc[-1]


# Display a subheading for the patient's current status
st.subheader("📋 Current Patient Status")


# Create three columns to display the health values side by side
col1, col2, col3 = st.columns(3)


# First column
with col1:

    # Display the patient's latest heart rate
    st.metric(
        "❤️ Heart Rate",
        f"{latest['HeartRate']} BPM"
    )


# Second column
with col2:

    # Display the patient's latest body temperature
    st.metric(
        "🌡️ Temperature",
        f"{latest['Temperature']} °C"
    )


# Third column
with col3:

    # Display the patient's latest oxygen level
    st.metric(
        "🩸 Oxygen Level",
        f"{latest['Oxygen']} %"
    )


# Draw a horizontal line to separate sections
st.write("---")


# Display heading for graphs
st.subheader("📈 Patient Health Graphs")


# Draw a line graph for Heart Rate values
st.line_chart(df["HeartRate"])


# Draw a line graph for Temperature values
st.line_chart(df["Temperature"])


# Draw a line graph for Oxygen values
st.line_chart(df["Oxygen"])


# Draw another horizontal line
st.write("---")


# Display heading for the complete patient records
st.subheader("📄 Patient Records")


# Display the entire CSV file as a table
st.dataframe(df)


# Draw another horizontal line
st.write("---")


# Display heading for patient condition
st.subheader("🚨 Patient Status")


# Check whether the patient is in a critical condition
# Conditions:
# Heart Rate > 100 BPM
# Temperature > 38°C
# Oxygen Level < 95%

if latest["HeartRate"] > 100 or latest["Temperature"] > 38 or latest["Oxygen"] < 95:

    # Show a red warning message if any condition is abnormal
    st.error("🔴 Patient Condition: Critical")

else:

    # Show a green success message if all readings are normal
    st.success("🟢 Patient Condition: Stable")
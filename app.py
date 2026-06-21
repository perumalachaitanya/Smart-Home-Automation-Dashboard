import streamlit as st

st.set_page_config(
    page_title="Smart Home Automation",
    layout="wide"
)

st.title("🏠 Smart Home Automation Dashboard")

st.sidebar.header("Sensor Inputs")

motion = st.sidebar.checkbox("Motion Detected")
low_light = st.sidebar.checkbox("Low Light")
door_open = st.sidebar.checkbox("Door Open")

temperature = st.sidebar.slider(
    "Temperature (°C)",
    15,
    50,
    25
)

security_mode = st.sidebar.checkbox("Security Mode")
manual_override = st.sidebar.checkbox("Manual Override")

st.divider()

light = False
fan = False
ac = False
alarm = False
energy_saving = False

if manual_override:
    st.subheader("Manual Control")

    light = st.checkbox("Light ON")
    fan = st.checkbox("Fan ON")
    ac = st.checkbox("AC ON")

else:

    if motion and low_light:
        light = True

    if temperature > 30:
        fan = True

    if temperature > 35:
        ac = True

    if security_mode and door_open:
        alarm = True

    if not motion:
        energy_saving = True

col1,col2,col3 = st.columns(3)

with col1:
    st.metric("Light", "ON" if light else "OFF")

with col2:
    st.metric("Fan", "ON" if fan else "OFF")

with col3:
    st.metric("AC", "ON" if ac else "OFF")

st.divider()

st.subheader("Security")

if alarm:
    st.error("🚨 SECURITY ALERT")
else:
    st.success("System Safe")

st.subheader("Energy Saving")

if energy_saving:
    st.warning("Energy Saving Active")
else:
    st.success("Normal Mode")

st.divider()

st.subheader("Automation Logic")

st.write("""
1. Motion + Low Light → Light ON
2. Temp > 30°C → Fan ON
3. Temp > 35°C → AC ON
4. Security Mode + Door Open → Alarm
5. No Motion → Energy Saving Mode
""")
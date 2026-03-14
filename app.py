import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from air_api import get_air_quality
from thresholds import thresholds, get_status
from ai_advisor import ask_ai

st.title("🌍 Air-Chem AI")
st.subheader("AI Powered Air Pollution Health Advisor")

city = st.text_input("Enter City Name")

asthma = st.checkbox("I have Asthma")
senior = st.checkbox("I am a Senior Citizen")

# store components globally
if "components" not in st.session_state:
    st.session_state.components = {}

if st.button("Analyze Air Quality"):

    if city == "":
        st.warning("Please enter a city name.")
    else:

        aqi, components = get_air_quality(city)

        # save components for AI use
        st.session_state.components = components

        st.header(f"Air Quality Index: {aqi}")

        df = pd.DataFrame(
            components.items(),
            columns=["Gas", "Value"]
        )

        st.subheader("Chemical Dashboard")

        for gas, value in components.items():

            if gas in thresholds:

                status, color = get_status(value, thresholds[gas])

                fig = go.Figure(go.Indicator(
                    mode="gauge+number",
                    value=value,
                    title={'text': gas.upper()},
                    gauge={
                        'axis': {'range': [0, thresholds[gas]*2]},
                        'bar': {'color': color}
                    }
                ))

                st.plotly_chart(fig)
                st.write(f"Status: **{status}**")

        st.subheader("Health Advisory")

        # safer checks to avoid crashes
        o3 = components.get("o3", 0)
        pm25 = components.get("pm2_5", 0)

        if asthma and o3 > thresholds.get("o3", 0):
            st.warning("⚠ Ozone levels are risky for asthma patients. Avoid outdoor activity.")

        elif senior and pm25 > thresholds.get("pm2_5", 0):
            st.warning("⚠ PM2.5 is high. Seniors should limit outdoor exposure.")

        else:
            st.success("Air quality is acceptable today.")


st.header("Ask the Environmental Scientist AI")

question = st.text_input("Ask about the air quality...")

if st.button("Ask AI"):

    if st.session_state.components == {}:
        st.warning("Please analyze air quality first.")
    elif question == "":
        st.warning("Please ask a question.")
    else:
        answer = ask_ai(question, st.session_state.components)
        st.write(answer)
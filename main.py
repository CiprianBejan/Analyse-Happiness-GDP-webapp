import pandas as pd
import streamlit as st
import plotly.express as px

st.title("In search for Happiness")


option_x = st.selectbox("Select the data for X-axis:",
                        ("GDP", "Generosity", "Happiness"))
option_y = st.selectbox("Select the data for Y-axis:",
                        ("Happiness", "Generosity", "GDP"))
st.subheader(f"{option_x} and {option_y}")

df = pd.read_csv("happy.csv")

match option_x:
    case "GDP":
        x_array = df["gdp"]
    case "Happiness":
        x_array = df["happiness"]
    case "Generosity":
        x_array = df["generosity"]

match option_y:
    case "GDP":
        y_array = df["gdp"]
    case "Happiness":
        y_array = df["happiness"]
    case "Generosity":
        y_array = df["generosity"]


figure = px.line(x=x_array,
                 y=y_array,
                 labels={"x": option_x, "y": option_y})
st.plotly_chart(figure)




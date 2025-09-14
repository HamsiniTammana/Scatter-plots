import streamlit as st
import pandas as pd
import plotly.express as px

# App title
st.title("📊 Simple Scatter Plot App")

# Upload dataset
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.subheader("📂 Dataset Preview")
    st.write(df.head())

    # Select X and Y axes
    columns = df.columns.tolist()
    x_axis = st.selectbox("Select X-axis", columns)
    y_axis = st.selectbox("Select Y-axis", columns)

    # Scatter Plot
    fig = px.scatter(df, x=x_axis, y=y_axis,
                     title=f"Scatter Plot: {x_axis} vs {y_axis}",
                     size_max=10)
    st.plotly_chart(fig)

else:
    st.info("👆 Please upload a CSV file to get started.")

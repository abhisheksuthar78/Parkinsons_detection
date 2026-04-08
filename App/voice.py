import streamlit as st
import joblib
import pandas as pd

df = pd.read_csv("../DATASETS/voice data set/parkinsons.data")
df = df.drop({'name','status'}, axis=1)

model_path = "../Models/voice_model_dt.joblib"
dt_voice_model = joblib.load(model_path)

default_values = [
    214.28900,260.27700,77.97300,0.00567,0.00003,0.00295,0.00317,0.00885,0.01884,0.19000,0.01026,0.01161,0.01373,0.03078,0.04398,21.20900,0.462803,0.664357,-5.724056,0.190667,2.555477,0.148569
]

def app():
    with open("style.css") as source_des:
        st.markdown(f"<style>{source_des.read()}</style>", unsafe_allow_html=True)
    st.markdown(f"<h1 style='text-align: center;'>Parkinson's Voice</h1>", unsafe_allow_html=True)
    st.write(df.head())

    inputs = {}
    for idx, column in enumerate(df.columns.to_list()):
        inputs[column] = st.text_input(
            f'Enter value for {column}', 
            value=str(default_values[idx])
        )

    if st.button('Predict'):
        val = [float(inputs[column]) for column in df.columns]
        pred = dt_voice_model.predict([val])
        if pred == 1:
            stat = "Parkinson's"
        else:
            stat = "Healthy"
        st.success(stat)

if __name__ == '__main__':
    app()

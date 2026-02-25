import pandas as pd 
import streamlit as st
import joblib

model = joblib.load('house_price_model.joblib')

st.title('House Price Prediction')
st.write('Enter the details of the house to predict its price.')

inputs =['SalePrice', 'OverallQual', 'GrLivArea', 'GarageArea', '1stFlrSF',
       'FullBath', 'YearBuilt', 'YearRemodAdd', 'MasVnrArea', 'Fireplaces',
       'BsmtFinSF1', 'LotFrontage', 'WoodDeckSF', 'OpenPorchSF', 'LotArea',
       'CentralAir']

input_data = {}
for features in inputs:
    if features == 'CentralAir':
        input_data[features] = st.selectbox(features, ['Y', 'N'], index = 0)
    else:
        input_data[features] = st.number_input(features, value=0.0, step =1.0 if features in ['OverallQual', 'FullBath', 'Fireplaces'] else 0.01)
if st.button('Predict'):
    input_data['CentralAir'] = 1 if input_data['CentralAir'] == 'Y' else 0
    input_df = pd.DataFrame([input_data],columns=inputs)
    input_df = pd.DataFrame([input_data])

# Remove SalePrice if it exists
    input_df = input_df.drop(columns=['SalePrice'], errors='ignore')

    prediction = model.predict(input_df)
    prediction = model.predict(input_df)
    st.success(f'Predicted House Price: ${prediction[0]:,.2f}')
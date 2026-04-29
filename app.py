import streamlit as st
import pickle


reg=pickle.load(open('car_model.pkl','rb'))
le=pickle.load(open('label_encoder.pkl','rb'))


st.title("Car Price Prediction App")


car_model= st.selectbox('select Car Model',le.classes_)

mileage=st.number_input("Enter Mileage(in miles)",min_value=0)

age=st.slider('Car Age(year)',0,12)

encoded_model=le.transform([car_model])[0]

if st.button('Prediction Price'):
    input_data=[[encoded_model,mileage,age]]

    predicted_price=reg.predict(input_data)

    st.success(f'Estimated Selling Price $:{predicted_price[0]}')
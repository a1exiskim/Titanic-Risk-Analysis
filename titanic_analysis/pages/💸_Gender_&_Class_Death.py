import streamlit as st
import pandas as pd 
import matplotlib.pyplot as plt
import plotly.express as px 
from analysis import (
    load_data,
    death_by_sex_class
)

tit_df = load_data()
data = death_by_sex_class(tit_df)

st.set_page_config(
    page_title= 'Death by Gender & Class',
    layout='wide'
)

st.title('Death by Gender & Class')

col1 = st.columns(1)[0]
with col1:
    st.subheader('Number of Deaths Based on Gender & Class')

col1.bar_chart(data, color= (['#5F5FC7', '#9871A6']))

st.subheader('''
    Analysis of Death Based on Class and Gender
''')

st.markdown(
    '''This bar chart visualizes the number of deaths based on gender and class aboard the Titanic.
        It illustrates the number of male and female passengers in different classes on board the ship, 
        emphasizing the difference in the number of deaths between the classes.

        Class 1: This class has the highest number of male deaths compared to females.
        Class 2: The number of deaths here are relatively lower compared to the other classes, but still dominated by males.
        Class 3: This class recorded the highest number of female deaths compared to male deaths.
'''
)
import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
from analysis import(
    load_data,
    death_of_males,
    death_of_females,
    pie_female_male
)

tit_df = load_data()
male_data = death_of_males(tit_df)
female_data = death_of_females(tit_df)
fig = pie_female_male(male_data, female_data)

st.set_page_config(
    page_title= 'Female vs Male Deaths',
    page_icon=':couple:',
    layout= 'centered'
)

st.title('Female vs Male Deaths')

col1, col2 = st.columns(2)

col1.subheader('Number of Male Deaths')
col1.metric('', male_data)

col2.subheader('Number of Female Deaths')
col2.metric('', female_data)

st.pyplot(fig) 

st.subheader('''
    Analysis of Death by Gender''')
st.markdown('''
    There is a significant imbalance, with male casualties far exceeding female casualties. 
    One major factor contributing to this difference was the policy of evacuation that is 
    usually referred to as “women and children first.” In the process of loading lifeboats, 
    women and children had a higher probability of survival due to priority. 
    As a result, a large number of men remained on board as lifeboats left for rescue, resulting 
    in a larger number of deaths among men.         
    
    In addition, other factors such as social norms and gender roles of the early 20th century may 
    also have played a part in the survival outcomes. Social norms of the early 20th century 
    indicated that men should assist with the evacuation process, allowing women and children to 
    board the lifeboats first. This may have caused many men to forgo their own chances of survival.
    
    
''')
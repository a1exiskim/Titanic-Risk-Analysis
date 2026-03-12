import streamlit as st
import plotly.express as px 
import pandas as pd
from analysis import(
    load_data,
    death_by_age
)

tit_df = load_data()
age_group_data = death_by_age(tit_df)

st.set_page_config(
    'Death by Age', 
    page_icon="🎂",
    layout= 'centered')
st.title('Death by Age')

col1 = st.columns(1)[0]

with col1:
    st.subheader('Number of Deaths by Age Group')

col1.bar_chart(age_group_data)

st.subheader('Analysis of Death Count by Age')

multi = ''' 
    The data from the chart above indicates individuals in the 20-30 age group experienced the highest number of deaths, 
    while the 70-80 age group had the lowests.

    This trend is presumably influenced by higher proportion of 20-30 year olds present on the ship
    compared to 70-80 year olds present. 

    We should also note that it has a postively skewed binomial distribution, which indicates that the 
    probabilty of survival for the younger age groups is significantly lower (p < 0.5). 
    '''
st.markdown(multi)

st.subheader('Possible Contributing Factors')

st.markdown('''
    1. Proportional Representation on the Ship
    The number of deaths in the 20-30 years age group can be explained to some extent by the 
    fact that this group represented a greater proportion of the passengers on the Titanic ship 
    compared to other groups. It is obvious that this group was more likely to be working or on a holiday,
    hence more represented on the ship compared to other groups. 
    Therefore, the proportion of deaths in this group can be explained by their proportion
    in the total number of passengers on the ship.
    
    2. Survival Bias and Lifeboat Access
    There is a common assumption that women and children were given priority during the evacuation, 
    the low presence of elderly passengers means that their survival rates might not have been 
    heavily impacted by such priority.
    Elderly individuals were less likely to be on board in significant numbers, 
    reducing the overall mortality in this group. 
    The higher mortality in the 20-30 age group may reflect the higher proportion of this group on the ship, 
    but also could indicate that this age group, typically more physically capable, may not have been prioritized
    for lifeboats in the same way women and children were, leading to a higher death toll.
            
    3. Socal Factors
    The significant number of younger passengers (20-30 years old) on board could be reflective of 
    societal trends at the time, where younger adults were more likely to travel and work aboard such ships. 
    However, despite being physically capable, they might have been at a higher risk due to their larger 
    representation and lack of special prioritization for lifeboats.
''')



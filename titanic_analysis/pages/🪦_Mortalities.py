import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from analysis import(
    load_data,
    mortality_by_sex_age,
    mortality_by_class_sex,
    mortality_by_class_age
)

data = load_data()
age_sex = mortality_by_sex_age(data)
class_sex = mortality_by_class_sex(data)
class_age = mortality_by_class_age(data)

st.set_page_config(
    page_title='Mortalities',
    # layout='wide'
)
st.title('Mortalities')

# col1, col2, col3 = st.columns(3)

st.subheader('Gender & Age Based Mortality')
st.bar_chart(age_sex, x_label='Age Groups', y_label='Mortality', color=['#F2BBEE', '#9AD0FC'], width='stretch')
st.subheader('Analysis of Mortality')
st.markdown('''
    Across nearly all age groups, male mortality is consistently higher than female mortality. This is in 
    line with historical reports on the Titanic disaster, where the priority in the rescue operations, known as 
    the “women and children first” principle, resulted in a higher mortality rate among males, given that there 
    were limited chances for males to access the lifeboats.
            
    Although it should be noted that while the difference between male and female mortality rates exists 
    in all age groups, it seems to be especially visible in the group of young and middle-aged adults, where
    male mortality remains high while female mortality is comparatively lower. This suggests that survival 
    advantages were not only gender-based but may also have interacted with age-related factors, such as family 
    structures or travel patterns.Additionally, the mortality patterns among older age groups show fewer 
    observations overall, which may reflect the relatively small number of elderly passengers aboard the ship.
                  
''')

st.subheader('Gender & Class Based Mortality')
st.bar_chart(class_sex, x_label='Class', y_label='Mortality', color=['#E0ADD0', '#649BE3'], width='stretch')
st.subheader('Analysis of Mortality')
st.markdown('''
    A clear pattern emerges: third-class passengers faced the highest mortality rate, and first-class 
    passengers faced the lowest mortality rate. It is likely that passenger class contributed to the 
    survival outcome in the Titanic disaster. 
    
    In all the classes, the death rate of males is higher than 
    that of females. This is in line with the historical account of the evacuation process, where women 
    and children were given priority over males. Therefore, the number of males who could not escape the 
    ship was more than that of females.
    
    This is especially seen in third-class passengers, where mortality is higher for both sexes. This may be 
    due to third-class passengers were located on lower decks , and there might have been difficulties in 
    reaching the lifeboats, while first-class passengers were located near the decks where the lifeboats were, 
    hence a higher survival probability. 
    
''')

st.subheader('Class & Age Based Mortality')
fig, ax = plt.subplots()

class_age.plot(kind='bar', ax=ax, color=['#D295ED', '#558CCF', '#9A75EB'])

ax.set_xlabel('Age Groups')
ax.set_ylabel('Mortality')

# control y-axis scale
ax.set_ylim(0, 1)

st.pyplot(fig)

st.subheader('Analysis of Mortality')
st.markdown('''
    One notable trend emerges when comparing all the classes, and it indicates that 
    third-class passengers always experienced the highest mortality rates in all age 
    groups except one, while first-class passengers experienced the lowest mortality 
    rates in all groups. Second-class passengers are in between in all cases.
    This pattern likely reflects the structural hierarchy on the ship, where first-class 
    passengers were located in cabins closer to the upper decks and the lifeboats, possibly
    providing them quicker access in case of emergency, while third-class passengers might 
    have been located on lower decks, possibly facing physical and informational barriers in 
    reaching the lifeboats on time.
            
    Age also appears to influence mortality outcomes. Mortality rates are seen to rise in a
    few age brackets, mostly in the lower passenger classes. However, it is likely that the 
    differences observed in the older age groups are because of the smaller number of elderly 
    passengers on board the ship. 
''')
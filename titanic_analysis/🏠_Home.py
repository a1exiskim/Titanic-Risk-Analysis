import streamlit as st
import time as time

st.set_page_config(
    page_title='Hello', 
    page_icon= "👋",
    layout='wide'

)

placeholder = st.empty()


def stream_title(text):
    for word in text.split(" "):
        time.sleep(0.4) 
        yield word 

streaming_text = ''

for word in stream_title('Welcome to The Titanic Mortality Analysis 👋'):
    streaming_text += (word+' ')
    placeholder.markdown(f'# {streaming_text}')



time.sleep(0.2)

st.subheader('About This Dashboard')
st.markdown('''
    This dashboard explores patterns of mortality aboard the RMS Titanic using 
    passenger data. By analyzing variables such as age, gender, and passenger class, 
    the visualizations provide insight into how different factors influenced survival 
    outcomes during the disaster.
            
    The Titanic tragedy is often discussed through historical narratives, but data analysis
    allows us to examine the event from a quantitative perspective. By presenting a series of 
    comparisons and charts, this data dashboard attempts to identify trends related to mortality rates 
    and helps reveal how structural and social factors may have affected survival rates.
            
    Users can navigate through the different sections to explore how age distribution, gender, 
    and ticket class relate to passenger mortality. Together, these visualizations offer a clearer 
    understanding of the patterns behind one of the most well-known maritime disasters in history.
''')

st.markdown("***Use*** ***sidebar*** ***to*** ***navigate*** ***between*** ***pages***")


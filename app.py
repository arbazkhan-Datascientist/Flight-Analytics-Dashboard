import streamlit as st
from DB_helper import DB
import plotly.graph_objects as go
import plotly.express as px

db = DB() # create object of DB Class for acess all method and function from DB class 



st.sidebar.title('Flights Analytics')

user_option = st.sidebar.selectbox('Menu',['Select One','Check Flights','Analytics'])

if user_option == 'Check Flights':
    st.title('Check Flights')

    col1,col2=st.columns(2)
    city = db.fetch_city_names()

    with col1:
       source =  st.selectbox('Source',sorted(city))

    with col2:
        destination = st.selectbox('Destination',sorted(city))

    if st.button('Search'):
        results = db.fetch_all_flights(source,destination)
        st.dataframe(results)


elif user_option == 'Analytics':
    st.title('Analytics')

    airline,frequency = db.fetch_airline_frequency()
    fig = go.Figure(
        go.Pie(
            labels = airline,
            values = frequency,
            hoverinfo = 'label+percent',
            textinfo = 'value' 
           )
        )
    
    st.header("pie chart")
    st.plotly_chart(fig)

    city,frequency1 = db.busy_airport()
    fig = px.bar(
        x=city,
        y=frequency1
    )
    

    st.plotly_chart(fig, theme="streamlit", use_container_width=True)
    

    date,frequency2 = db.daily_frequency()
    fig = px.line(
        x=date,
        y=frequency2
    )
    

    st.plotly_chart(fig, theme="streamlit", use_container_width=True)



else:
    st.title(' About this Project')
    st.markdown("""Flight Analytics Dashboard is a dynamic web application
developed by Arbaz Khan using Python, Streamlit,
MySQL, Plotly, and other supporting libraries.

This project is designed to analyze and visualize
flight-related data in an interactive and user-friendly way.

The application is directly connected to a MySQL database,
allowing real-time data retrieval from the backend.

Users can search flight information, explore routes,
and analyze airport traffic efficiently.

Interactive charts and visualizations are generated
using Plotly to transform raw data into meaningful insights.

The project demonstrates practical skills in
Data Analytics, Database Management, Backend Development,
and Data Visualization.

Technologies Used:
• Python
• Streamlit
• MySQL
• Plotly
• Pandas
• MySQL Connector

Developed by: Arbaz Khan""")
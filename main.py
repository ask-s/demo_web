import streamlit as st  


name = st.text_input("Enter your name : ")
fname = st.text_input("Enter your Father name : ")
address = st.text_area("Enter your Text : ")
classdata = st.selectbox("Enter your Class : ", (1,2,3,4,5,6))

button = st.button("Done")
if button : 
     st.markdown(f"""
                 name : {name}
                 Father name : {fname}
                 address : {address}
                 class : {classdata}
                 """)
     
import streamlit as st
from PIL import Image
from api_calling import finding_code_issue, code_solution


st.title("Debug Your Code")
st.markdown("Upload your code image Ai will guide how to fix your code")

with st.sidebar:
    st.header("Control")
    
    img = st.file_uploader("Upload the photo of your code", type=('jpg','png','jpeg'),)
    if img:
        PIL_image = Image.open(img)
        st.subheader("Uploded image")
        st.image(img)
        
    option = st.selectbox("How you want to solve the problem",options=('Hint','Solution with code'),index=None)
    button = st.button("Initiate ai",type="primary")
    
if button:
    if not img:
        st.error("upload your code image")
    if not option:
        st.error("Select your option")
        
    if img and option:
        # Issue
        with st.container(border=True):
            st.subheader("The Issue")
            with st.spinner("In progress..."):
                generated_issue = finding_code_issue(PIL_image)
                st.markdown(generated_issue)
                            
        # soluation
        with st.container(border=True):
            st.subheader("The Solution")
            with st.spinner("In progress..."):
                generated_solution = code_solution(PIL_image,option)
                st.markdown(generated_solution)
    
    
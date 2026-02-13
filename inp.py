import streamlit as st
st.set_page_config(page_title="info card")
st.title("create a card")
st.write("fill in the requaierments")
col1, col2 = st.columns(2)
with col1:
    name = st.text_input("full name")
    job = st.text_input("job title")
    email = st.text_input('email address')
with col2:
    bgcolor = st.color_picker("card backdround")
    txtcolor = st.color_picker("text color")
try:
    with open("inp.html", "r", encoding="utf-8") as  f:
        html_template = f.read()
        final_card = html_template.replace('{{NAME}}', name)\
            .replace("{{JOB}}", job)\
                .replace("{{eADDRESS}}", email)\
                    .replace("{{bgcolor}}", bgcolor)\
                        .replace("{{txtcolor}}", txtcolor)
    st.markdown(final_card, unsafe_allow_html=True)
except FileNotFoundError:
    st.error("error")

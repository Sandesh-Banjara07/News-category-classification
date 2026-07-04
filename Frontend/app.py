import streamlit as st

from utils.utility import hit_backend

st.header("News Category Classification ")
st.divider()

long_text = "This is the News Category Classification App. You can enter a news article or text in the input box below, and the app will classify it into one of the predefined categories using a machine learning model. The model has been trained on a dataset of news articles and can predict categories such as politics, sports, technology, entertainment, and more. Please enter your text and click the 'Classify' button to see the predicted category." 

with st.container(height=150):
    st.markdown(long_text)

txt = st.text_area("Enter your text here you want to classify.", height=200, max_chars=5000, placeholder="Type your text here...")




prediction_button = st.button("Predict", type="primary")
if prediction_button:
    if not txt:
            st.warning("Please enter some text to classify.")
    else:
            response_dict = hit_backend(txt)
            st.success(f"The category of the news article is {response_dict.json()['Category']}" , icon="✅")
            




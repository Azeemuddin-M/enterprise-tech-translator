import streamlit as st
from ai_engine import TechTranslator


translator_bot = TechTranslator(api_key="YOUR_GROQ_API_KEY_HERE") 


st.set_page_config(page_title="Enterprise Translator", page_icon="👔")
st.title("👔 Enterprise Tech Translator")
st.markdown("*Built with Python, Streamlit, and Object-Oriented Architecture.*")


col1, col2 = st.columns(2)
with col1:
    audience = st.selectbox("Select Target Audience:", ("The CEO", "A 10-year-old", "Marketing Team"))
with col2:
    creativity = st.slider("AI Creativity (Temperature)", 0.0, 1.0, 0.5)

user_text = st.text_area("Paste Technical Data Here:", height=150)


if st.button("Translate Logic"):
    if user_text:
        with st.spinner("Pinging Groq Cloud..."):
            # Call the translate method from our OOP class
            result = translator_bot.translate(user_text, audience, creativity)
            
            st.success("Translation Complete")
            st.info(result)
    else:
        st.warning("Please input technical text first.")
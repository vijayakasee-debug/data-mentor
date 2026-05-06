import streamlit as st
from openai import OpenAI

client = OpenAI(
    api_key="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",
    base_url="https://api.groq.com/openai/v1"
)

st.set_page_config(page_title="Data Mentor", page_icon="📈")
st.balloons()
st.title("Data Learning Assistant")
st.write("Happ Birthday!")

with st.sidebar:
    st.header("What are you learning right now?")
    mode = st.selectbox(
        "Select your tool: ",
        ["Power BI (DAX)", "Excel Formulas", "Python (Pandas)"]
    )
    st.markdown("---")
    st.write("Made with love by Vijaya")

query = st.text_area("What's the problem you need help with?",placeholder = "e.g., how do I calculate a 7-day rolling average?")
if st.button("Get Help!"):
    if query:
        system_prompt = f"""You are a professional Data Analyst Mentor. 
        Your student is new to {mode}.
        Structure your response like this:
        1. THE LOGIC: Explain the concept in plain English (e.g., explain what 'Filter Context' is).
        2. THE STEPS: Give a 1-2-3 list of where to click or what to type.
        3. THE SOLUTION: Provide the exact code or formula in a copyable block.
        4. INTERVIEW TIP: Mention one way this topic might come up in a job interview.
        Be encouraging and clear!"""

        with st.spinner("Thinking through your problem... "):
            try:
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": query}
                    ]
                )
                st.markdown(response.choices[0].message.content)
            except Exception as e:
                st.error(f"error: {e}")
    else:
        st.warning("Please type a question first!")
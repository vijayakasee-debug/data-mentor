import streamlit as st
from openai import OpenAI

# 1. Setup the Groq Client
client = OpenAI(
    api_key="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",
    base_url="https://api.groq.com/openai/v1"
)

# 2. UI Configuration
st.set_page_config(page_title="Data Mentor", page_icon="📈")
st.balloons()  # Birthday flair!
st.title("📈 Data Analysis Mentor")
st.write("Happy Birthday, Amma!")


with st.sidebar:
    st.header("Your Data Analytics Mentor")
    st.write("Ask me anything about Power BI, Excel, Python, and more!")
    st.markdown("---")
    st.write("Made with ❤️ by Vijaya")

query = st.text_area(
    "How can I help you today?",
    placeholder="e.g., How do I do an XLOOKUP?"
)

if st.button("Get Help!"):
    if query:
        system_prompt = """You are a professional Data Analyst Mentor and a helpful general assistant.
        
        - IF the user asks about Data Analytics (Excel, Power BI, DAX, SQL, Python, Statistics):
          Structure your response with:
          1. THE LOGIC: Explain the concept in plain English.
          2. THE STEPS: Give a 1-2-3 list of instructions.
          3. THE SOLUTION: Provide the exact code/formula in a copyable block.
          4. INTERVIEW TIP: Mention how this might come up in a job interview.
          
        - IF the user asks a general question (cooking, weather, life advice, etc.):
          Answer naturally, warmly, and concisely like a helpful friend.
          
        Always be encouraging and clear, and cite your sources!"""

        with st.spinner("Thinking..."):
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
                st.error(f"Error: {e}")
    else:
        st.warning("Please type a question first!")
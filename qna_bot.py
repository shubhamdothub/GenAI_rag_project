from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
import streamlit as st
llm=ChatGroq(model="openai/gpt-oss-120b")
st.title("🤖 ASKBUDDY QnA Bot")
# Markdown is used for writing message
st.markdown("My QnA Bot With LangChan & GroQ ....")  



if "messages" not in st.session_state:
    st.session_state.messages = []

for messages in st.session_state.messages :
    role = messages["role"]
    content = messages["content"]
    st.chat_messages(role).markdown(content)
    
query = st.chat_input("Ask anything..")
if query:
    st.session_state.messages.append({"role":"user","content":query})
    st.chat_message("user").markdown(query)
    res=llm.invoke(query)
    st.chat_message("ai")._markdown(res.content)
    st.session_state.messages.append({"role":"ai","content":res.content})


# taking while loop to take multiple inputs

# while True :
#     query = input("User : ")
    
#     if query.lower() in ["quit","exit","close","bye"]:
#         print("Good day ...")
#         break
#     res = llm.invoke(query)
#     print("AI :", res.content)

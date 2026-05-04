import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from generation.rag_pipeline import generate_answer 

# page configuration 
st.set_page_config(
    page_title = "AI Engineering RAG ChatBot",
    page_icon = "🤖",
    layout="wide"
) 

# Title 
st.title("AI Engineering RAG ChatBot")
st.markdown("Ask questions about AI Engineering, RAG, LLMs, and more.")

# session state for chat history 
if "chat_history" not in st.session_state: 
    st.session_state.chat_history = []

# DISPLAY CHAT HISTORY 

for chat in st.session_state.chat_history:
    st.chat_message("user").write(chat["question"])
    st.chat_message("assistant").write(chat["answer"])


# user input 
user_query = st.chat_input("Ask a question")

# Handle query 
if user_query: 
    # display user message 
    st.chat_message("user").write(user_query)

    with st.spinner("Retrieving + reasoning... 🧠"): 

        answer, docs = generate_answer(user_query)

    # display assistant response 
    # st.chat_message("assistant").write(answer)

    # STREAMING EFFECT (SIMULATED)
   
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""

        for chunk in answer.split():
            full_response += chunk + " "
            message_placeholder.markdown(full_response + "▌")

        message_placeholder.markdown(full_response)

    # save to history 
    st.session_state.chat_history.append(
        {"question": user_query, "answer": answer, "docs": docs}
    )

# --- Display Sources ---
if st.session_state.chat_history:

    st.markdown("---")
    st.subheader("📚 Sources")

    last_interaction = st.session_state.chat_history[-1]

    for i, doc in enumerate(last_interaction["docs"]):

         # ✅ Clean file name (remove full path)
        source_path = doc.metadata.get("source", "Unknown")
        filename = os.path.basename(source_path)

        with st.expander(f"Source {i+1}"):
            
            st.write("📄 Content Preview:")
            st.write(doc.page_content)

            st.write("📌 Source:")
            st.write(doc.metadata['title'])
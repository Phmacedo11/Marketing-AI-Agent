import streamlit as st
from src.agent import agent

st.title("📊 Marketing Campaign Intelligence")
st.caption("Faça perguntas sobre as campanhas de marketing em linguagem natural")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Digite sua pergunta..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Analisando..."):
            try:
                result = agent.invoke(
                    {"messages": [{"role": "user", "content": prompt}]},
                    {"configurable": {"thread_id": "session_1"}},
                )
                response = result["messages"][-1].content
            except Exception as e:
                response = f"Erro ao processar a pergunta: {e}"
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
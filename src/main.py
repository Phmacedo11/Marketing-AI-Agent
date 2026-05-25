from src.agent import agent

while True:
    question = input("Digite sua pergunta: ")
    if question.lower() == "sair":
        break
    
    try:
        result = agent.invoke(
            {"messages":[{"role":"user", "content": question}]},
            {"configurable": {"thread_id": "session_1"}},
        )
        print(result["messages"][-1].content)

    except Exception as e:
        print(f"Erro ao processar a pergunta: {e}")
    

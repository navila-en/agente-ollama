from langgraph.prebuilt import create_react_agent
from langchain_ollama import ChatOllama
from tools import obtener_hora_actual, sumar_numeros, invertir_texto

llm = ChatOllama(model="llama3.2", temperature=0)

herramientas = [obtener_hora_actual, sumar_numeros, invertir_texto]

agente = create_react_agent(llm, tools=herramientas)

def iniciar_terminal():
    print("\n[SISTEMA] Agente en línea. Matriz actualizada. (Escribe 'salir' para abortar)")
    while True:
        comando = input("\nUsuario: ")
        if comando.lower() == 'salir':
            print("[SISTEMA] Desconectando protocolos...")
            break
        
        respuesta = agente.invoke({"messages": [("user", comando)]})
        
        ultimo_mensaje = respuesta["messages"][-1].content
        print(f"Agente: {ultimo_mensaje}")

if __name__ == "__main__":
    iniciar_terminal()
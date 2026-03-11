from langchain_core.tools import tool
from datetime import datetime

@tool
def obtener_hora_actual() -> str:
    """Devuelve la hora y fecha actual del sistema."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@tool
def sumar_numeros(a: float, b: float) -> float:
    """Suma dos números cualesquiera."""
    return a + b

@tool
def invertir_texto(texto: str) -> str:
    """Invierte el orden de los caracteres en una cadena de texto."""
    return texto[::-1]
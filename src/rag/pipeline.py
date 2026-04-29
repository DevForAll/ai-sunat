from os import getenv
from agents.promts import SUNAT_SYSTEM_PROMPT
from clients.client_llm import LLMClient
from models.schemas import RespuestaTributaria
from dotenv import load_dotenv
load_dotenv()


def demo_consulta_tributaria(pregunta: str) -> RespuestaTributaria:
    """
    Función demo que procesa una consulta tributaria.
    Esta función se integrará en proyectos/sunat-ai/src/ en módulos posteriores.
    """
    cliente = LLMClient(
        modelo="gpt-4o",
        temperatura=0.0,      # Determinista para respuestas legales
        max_tokens=1500,
    )

    tax_response = cliente.llamar(
        system_prompt=SUNAT_SYSTEM_PROMPT,
        user_message=pregunta,
        schema=RespuestaTributaria,
    )
    return tax_response

if __name__ == "__main__":
    print("=" * 60)
    print("LAB01-01 — Cliente API SUNAT AI")
    print("=" * 60)

    # Verificar API key
    if not getenv("OPENAI_API_KEY"):
        print("❌ ERROR: OPENAI_API_KEY no está configurada en .env")
        exit(1)

    # Prueba 1: Consulta simple
    print("\n📋 PRUEBA 1: Consulta tributaria simple")
    print("-" * 40)
    pregunta_1 = (
        "Tengo una bodega con ventas mensuales de S/5,000. "
        "¿Qué régimen tributario me conviene más?"
    )
    print(f"Pregunta: {pregunta_1}")

    try:
        respuesta = demo_consulta_tributaria(pregunta_1)
        print(f"\n✅ Respuesta: {respuesta.respuesta}")
        print(f"📖 Artículo citado: {respuesta.articulo_citado or 'No aplica'}")
        print(f"🔍 Confianza: {respuesta.confianza:.0%}")
        print(f"👨‍💼 Requiere contador: {respuesta.requiere_contador}")
        print(f"⚠️  Disclaimer: {respuesta.disclaimer}")
    except Exception as e:
        print(f"❌ Error: {e}")

    # Prueba 2: Consulta compleja (debe activar requiere_contador=True)
    print("\n📋 PRUEBA 2: Consulta compleja (debe pedir contador)")
    print("-" * 40)
    pregunta_2 = (
        "Mi empresa es una SA con tres socios y facturamos $2M anuales. "
        "¿Cómo optimizamos nuestra carga tributaria con dividendos?"
    )
    print(f"Pregunta: {pregunta_2}")

    try:
        respuesta_2 = demo_consulta_tributaria(pregunta_2)
        print(f"\n✅ Respuesta (resumen): {respuesta_2.respuesta[:200]}...")
        print(f"👨‍💼 Requiere contador: {respuesta_2.requiere_contador}")
    except Exception as e:
        print(f"❌ Error: {e}")

    print("\n" + "=" * 60)

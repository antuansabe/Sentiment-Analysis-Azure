import os
from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.ai.textanalytics import TextAnalyticsClient

# Cargar las variables de entorno
load_dotenv()

# Obtener las credenciales
key = os.getenv('AZURE_LANGUAGE_KEY')
endpoint = os.getenv('AZURE_LANGUAGE_ENDPOINT')

# Crear el cliente de Azure
def authenticate_client():
    credential = AzureKeyCredential(key)
    client = TextAnalyticsClient(endpoint=endpoint, credential=credential)
    return client

# Función para analizar sentimientos
def analyze_sentiment(client, documents):
    print("\n🔍 ANALIZANDO SENTIMIENTOS...\n")
    
    response = client.analyze_sentiment(documents=documents)[0]
    
    print(f"📝 Texto analizado: '{documents[0]}'")
    print(f"\n✨ Sentimiento detectado: {response.sentiment.upper()}")
    print(f"\n📊 Puntuaciones de confianza:")
    print(f"   • Positivo: {response.confidence_scores.positive:.2%}")
    print(f"   • Neutral:  {response.confidence_scores.neutral:.2%}")
    print(f"   • Negativo: {response.confidence_scores.negative:.2%}")
    
    return response

# Programa principal
if __name__ == "__main__":
    print("=" * 60)
    print("🎯 DETECTOR DE SENTIMIENTOS CON AZURE AI")
    print("=" * 60)
    
    # Crear el cliente
    client = authenticate_client()
    
    # Textos de ejemplo para probar
    ejemplos = [
        "¡Estoy contento con el gobierno actual .",
        "Pues que te digo, hay va masomenos",
        "pinche gobierno culero, no funciona"
    ]
    
    # Analizar cada ejemplo
    for i, texto in enumerate(ejemplos, 1):
        print(f"\n{'=' * 60}")
        print(f"EJEMPLO {i}")
        print(f"{'=' * 60}")
        analyze_sentiment(client, [texto])
    
    print(f"\n{'=' * 60}")
    print("✅ ANÁLISIS COMPLETADO")
    print(f"{'=' * 60}\n")
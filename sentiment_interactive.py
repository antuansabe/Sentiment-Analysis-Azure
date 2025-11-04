import os
from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.ai.textanalytics import TextAnalyticsClient

# Cargar las variables de entorno
load_dotenv()

key = os.getenv('AZURE_LANGUAGE_KEY')
endpoint = os.getenv('AZURE_LANGUAGE_ENDPOINT')

def authenticate_client():
    credential = AzureKeyCredential(key)
    client = TextAnalyticsClient(endpoint=endpoint, credential=credential)
    return client

def get_sentiment_emoji(sentiment):
    """Devuelve un emoji según el sentimiento"""
    emojis = {
        'positive': '😊',
        'neutral': '😐',
        'negative': '😞'
    }
    return emojis.get(sentiment.lower(), '🤔')

def analyze_sentiment_interactive(client, text):
    response = client.analyze_sentiment(documents=[text])[0]
    emoji = get_sentiment_emoji(response.sentiment)
    
    print(f"\n{'='*60}")
    print(f"{emoji} RESULTADO DEL ANÁLISIS {emoji}")
    print(f"{'='*60}")
    print(f"\n📝 Tu texto: '{text}'")
    print(f"\n✨ Sentimiento: {response.sentiment.upper()}")
    print(f"\n📊 Confianza:")
    print(f"   • Positivo: {response.confidence_scores.positive:.2%}")
    print(f"   • Neutral:  {response.confidence_scores.neutral:.2%}")
    print(f"   • Negativo: {response.confidence_scores.negative:.2%}")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🎯 DETECTOR DE SENTIMIENTOS INTERACTIVO")
    print("="*60)
    print("\nEscribe cualquier texto y te diré qué sentimiento tiene.")
    print("Escribe 'salir' para terminar.\n")
    
    client = authenticate_client()
    
    while True:
        texto = input("💬 Escribe tu texto: ").strip()
        
        if texto.lower() == 'salir':
            print("\n👋 ¡Hasta pronto!\n")
            break
        
        if texto:
            analyze_sentiment_interactive(client, texto)
        else:
            print("⚠️  Por favor escribe algo.\n")
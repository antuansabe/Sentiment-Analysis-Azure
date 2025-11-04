# 🎯 Sentiment Analysis con Azure AI

Proyecto de análisis de sentimientos usando **Azure AI Language Service**. 
Detecta si un texto es positivo, negativo o neutral con niveles de confianza.

## 📋 Descripción

Este proyecto forma parte de mi aprendizaje práctico con **Azure AI Services** después de obtener la certificación **AI-900**. 

El detector analiza texto en español o inglés y devuelve:
- 😊 Sentimiento: Positivo / Neutral / Negativo
- 📊 Porcentajes de confianza para cada categoría

## 🛠️ Tecnologías

- **Python 3.x**
- **Azure AI Language Service** (Text Analytics)
- **azure-ai-textanalytics** SDK
- **python-dotenv** para variables de entorno

## 📦 Instalación

1. **Clona el repositorio:**
```bash
git clone https://github.com/antuansabe/Sentiment-Analysis-Azure.git
cd Sentiment-Analysis-Azure
```

2. **Crea un entorno virtual:**
```bash
python3 -m venv venv
source venv/bin/activate  # En Mac/Linux
# venv\Scripts\activate   # En Windows
```

3. **Instala las dependencias:**
```bash
pip install -r requirements.txt
```

4. **Configura tus credenciales de Azure:**

Crea un archivo `.env` en la raíz del proyecto:
```env
AZURE_LANGUAGE_KEY=tu_clave_aqui
AZURE_LANGUAGE_ENDPOINT=https://tu-recurso.cognitiveservices.azure.com/
```

> ⚠️ **Nunca compartas tus claves en GitHub**

## 🚀 Uso

### Versión con ejemplos predefinidos:
```bash
python sentiment_detector.py
```

### Versión interactiva:
```bash
python sentiment_interactive.py
```

Escribe cualquier texto y obtén el análisis de sentimiento en tiempo real.

## 📊 Ejemplo de Salida
```
🔍 ANALIZANDO SENTIMIENTOS...

📝 Texto analizado: '¡Me encanta este proyecto!'

✨ Sentimiento detectado: POSITIVE

📊 Puntuaciones de confianza:
   • Positivo: 98.50%
   • Neutral:  1.20%
   • Negativo: 0.30%
```

## 🔑 Requisitos de Azure

Para usar este proyecto necesitas:

1. Una cuenta de Azure (tier gratuito funciona)
2. Crear un recurso de **Language Service** en el portal de Azure
3. Obtener tu **Key** y **Endpoint**

👉 [Documentación oficial de Azure AI Language](https://learn.microsoft.com/azure/ai-services/language-service/)

## 📚 Aprendizajes

Este proyecto me ayudó a dominar:

- ✅ Configuración y uso de Azure AI Language Service
- ✅ Autenticación con Azure SDK usando credenciales
- ✅ Manejo de variables de entorno de forma segura
- ✅ Interpretación de scores de confianza en ML
- ✅ Buenas prácticas con entornos virtuales en Python

## 🎓 Certificación

Parte del camino hacia certificaciones Azure:
- ✅ **AI-900**: Azure AI Fundamentals (Completado)
- 🎯 Próximo objetivo: **AI-102** Azure AI Engineer Associate

## 👤 Autor

**Antonio Fernandez**
- GitHub: [@antuansabe](https://github.com/antuansabe)
- Email: antuansabe@gmail.com

## 📝 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

---

⭐ Si este proyecto te fue útil, ¡déjame una estrella en GitHub!

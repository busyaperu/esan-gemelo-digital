#!/bin/bash

# "Gemelo Digital" de ESAN - Script de instalación
# Usando Together.ai (más barato que Claude)

echo "🤡 Instalando el 'Gemelo Digital'..."

# Crear entorno virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependencias (openai en lugar de anthropic)
pip install --break-system-packages \
    fastapi \
    uvicorn \
    chromadb \
    openai \
    pypdf2 \
    sentence-transformers \
    python-multipart

echo "✅ 'Gemelo Digital' instalado. Tiempo: 5 minutos."
echo "🎪 Preparado para impresionar a los 'expertos'"
echo ""
echo "Configurar API key:"
echo "export TOGETHER_API_KEY='tu-key-aqui'"

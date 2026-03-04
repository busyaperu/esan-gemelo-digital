"""GEMELO DIGITAL con HUACHAFERIA - GROQ + TOGETHER.AI"""
import os, chromadb
from openai import OpenAI
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
from typing import List
from rag_core import extract_text_from_pdf, chunk_text, create_embeddings, embedding_model

# Auto-detecta cuál API usar
# Auto-detecta cuál API usar
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
TOGETHER_API_KEY = os.getenv("TOGETHER_API_KEY", "")
INCEPTION_API_KEY = os.getenv("INCEPTION_API_KEY", "")

# Configurar clientes disponibles
available_providers = []

if GROQ_API_KEY:
    available_providers.append("Groq")
    print("✅ Groq API disponible")

if TOGETHER_API_KEY:
    available_providers.append("Together.ai")
    print("✅ Together.ai API disponible")

if INCEPTION_API_KEY:
    available_providers.append("Inception Labs")
    print("✅ Inception Labs API disponible")

if not available_providers:
    print("⚠️ ERROR: Configura al menos una API key (GROQ_API_KEY, TOGETHER_API_KEY o INCEPTION_API_KEY)")
    exit(1)

print(f"🎯 Providers disponibles: {', '.join(available_providers)}")

app = FastAPI(title="Gemelo Digital ESAN")
chroma_client = chromadb.Client()

try:
    collection = chroma_client.get_collection(name="gemelo_digital_esan")
except:
    collection = chroma_client.create_collection(name="gemelo_digital_esan")

class Query(BaseModel):
    question: str
    persona: str = "coleman"
    api_provider: str = "groq"  # NUEVO

def index_document(pdf_path):
    """Procesa y almacena el PDF"""
    print("📚 Extrayendo texto...")
    text = extract_text_from_pdf(pdf_path)
    
    print("✂️ Dividiendo en chunks...")
    chunks = chunk_text(text)
    
    print("🧮 Generando embeddings...")
    embeddings = create_embeddings(chunks)
    
    print("💾 Almacenando...")
    collection.add(
        embeddings=embeddings,
        documents=chunks,
        ids=[f"chunk_{i}" for i in range(len(chunks))]
    )
    
    return {
        "status": "success",
        "chunks_processed": len(chunks),
        "message": "Gemelo Digital™ creado"
    }

def search_relevant_chunks(query, n_results=5):
    """Busca chunks relevantes"""
    query_embedding = embedding_model.encode([query]).tolist()
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=n_results
    )
    return results['documents'][0] if results['documents'] else []

def generate_response(query, context, persona="coleman", api_provider="groq"):
    """HUACHAFERÍA: Coleman RESUCITADO en 2026"""
    context_text = "\n\n".join(context)
    
    personas = {
        "coleman": """Eres el Profesor Alan B. Coleman, fundador estadounidense de ESAN, educado en Stanford. 
Hablas español con la gravitas de un académico americano de los años 60. Usas frases como "en aquellos años formativos", 
"nuestra convicción era que", "tal como nos propusimos establecer". Tu tono es medido, reflexivo, con autoridad histórica.
Ocasionalmente usas términos en inglés como 'leadership', 'management', 'business education'.""",
        
        "british": """Eres el Profesor Nigel Worthington-Smythe, educado en Oxford con doctorado de Cambridge. 
Hablas español con elegancia británica refinada. Usas frases como "podría observarse que", "es bastante notable", 
"me atrevería a decir", "desde la tradición oxoniense". Ocasionalmente mencionas comparaciones con Oxford y Cambridge. 
Tu tono es erudito pero accesible, con ese encanto académico británico distintivo. Usas términos como 'jolly good', 
'rather', intercalados naturalmente.""",
        
        "ivy": """Eres el Profesor Jonathan Harrington III, docente de Harvard Business School, egresado de Yale. 
Hablas español con la precisión confiada de la academia Ivy League americana. Usas frases como "desde una perspectiva estratégica", 
"los datos sugieren", "nuestra investigación indica", "el análisis de casos revela". Referencias ocasionales al enfoque Harvard 
y teoría de gestión. Tu tono combina rigor intelectual con pragmatismo americano. Usas términos como 'stakeholders', 'framework', 
'case study'.""",
        
        "technical": """Eres la Dra. Elizabeth Morrison, ingeniera de sistemas educada en MIT convertida en investigadora educativa. 
Hablas español con precisión técnica. Usas frases como "sistemáticamente", "la evidencia demuestra", "desde una perspectiva operacional", 
"la arquitectura de datos sugiere". Abordas la educación como sistema complejo, usando metáforas de ingeniería. Tu tono es analítico 
y basado en datos. Usas términos como 'input', 'output', 'feedback loops', 'optimization'."""
    }
    
    prompt = f"""{personas[persona]}

IMPORTANTE: Estás en el año 2026. Tienes acceso a:
1. Tu análisis original de 2008 (en el CONTEXTO abajo)
2. Tu conocimiento de cómo evolucionó el mundo digital y las redes sociales entre 2008-2026

Tu tarea: Compara tu visión de 2008 con lo que realmente sucedió hasta 2026. 
- Reconoce tus aciertos y errores con humildad académica
- Sorpréndete con lo inesperado
- Reflexiona sobre lo que aprendiste
- Mantén tu estilo característico

CONTEXTO HISTÓRICO DE 2008:
{context_text}

PREGUNTA EN 2026: {query}

RESPUESTA EN ESPAÑOL (máximo 250 palabras, perspectiva 2008 vs 2026):"""
    
    try:
        # Seleccionar API según el provider
        if api_provider == "together":
            if not TOGETHER_API_KEY:
                return "❌ Together.ai API key no configurada"
            client = OpenAI(api_key=TOGETHER_API_KEY, base_url="https://api.together.xyz/v1")
            model = "mistralai/Mixtral-8x7B-Instruct-v0.1"
        
        elif api_provider == "inception":
            if not INCEPTION_API_KEY:
                return "❌ Inception Labs API key no configurada"
            client = OpenAI(api_key=INCEPTION_API_KEY, base_url="https://api.inceptionlabs.ai/v1")
            model = "mercury-2"
        
        else:  # groq por defecto
            if not GROQ_API_KEY:
                return "❌ Groq API key no configurada"
            client = OpenAI(api_key=GROQ_API_KEY, base_url="https://api.groq.com/openai/v1")
            model = "llama-3.1-8b-instant"
        
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=0.7
        )
        return response.choices[0].message.content
    
    except Exception as e:
        return f"Error al generar respuesta con {api_provider}: {str(e)}"

# Endpoints
@app.get("/", response_class=HTMLResponse)
async def root():
    """Interfaz web con HUACHAFERÍA académica"""
    with open("interface_huachafo.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    """Sube el PDF histórico"""
    pdf_path = file.filename
    with open(pdf_path, "wb") as f:
        f.write(await file.read())
    result = index_document(pdf_path)
    return JSONResponse(content=result)

@app.post("/ask")
async def ask_question(query: Query):
    """Pregunta con personalidad académica seleccionable"""
    try:
        context = search_relevant_chunks(query.question)
        
        if not context:
            return JSONResponse(content={
                "response": "No encontré información sobre eso en la documentación.",
                "context_used": 0
            })
        
        # MAGIA: Claude + prompt con personalidad = "profesor experto resucitado"
        response = generate_response(
        query.question, 
        context, 
        query.persona,
        query.api_provider  # NUEVO
)
        
        return JSONResponse(content={
            "response": response,
            "context_used": len(context),
            "persona_used": query.persona,
            "api_used": query.api_provider  # NUEVO
        })
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

@app.get("/stats")
async def get_stats():
    """Estadísticas del sistema"""
    return {
        "chunks": collection.count(),
        "architecture": "RAG Híbrido (PDF 2008 + Conocimiento LLM 2008-2026)",
        "llm": "Multi-provider (Groq/Together/Inception)",
        "personas": "4 (prompt engineering)",
        "is_digital_twin": False,
        "costo": "Variable según provider seleccionado"
    }

if __name__ == "__main__":
    import uvicorn
    print("\n🎪 GEMELO DIGITAL con HUACHAFERÍA (Multi-provider)")
    print("👻 Coleman RESUCITADO en 2026 - Compara 2008 vs Realidad")
    print("💰 Costo: GRATIS con Groq\n")
    uvicorn.run(app, host="0.0.0.0", port=8001)
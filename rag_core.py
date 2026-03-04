"""
GEMELO DIGITAL DE ESAN™ - Parte 1: Procesamiento
(Realmente solo un RAG básico)
"""

import PyPDF2
from typing import List
from sentence_transformers import SentenceTransformer

# Configuración
CHUNK_SIZE = 500
OVERLAP = 50

# Modelo de embeddings
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

def extract_text_from_pdf(pdf_path: str) -> str:
    """Extrae texto del PDF"""
    text = ""
    with open(pdf_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        for page in pdf_reader.pages:
            text += page.extract_text()
    return text

def chunk_text(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = OVERLAP) -> List[str]:
    """Divide texto en chunks"""
    chunks = []
    start = 0
    text_length = len(text)
    
    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end]
        
        if end < text_length:
            last_period = chunk.rfind('.')
            if last_period != -1:
                end = start + last_period + 1
                chunk = text[start:end]
        
        chunks.append(chunk.strip())
        start = end - overlap
    
    return chunks

def create_embeddings(chunks: List[str]) -> List[List[float]]:
    """Convierte texto en vectores"""
    embeddings = embedding_model.encode(chunks)
    return embeddings.tolist()

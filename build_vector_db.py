import os
import glob
import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# --- CONFIGURAÇÃO ---
INDEX_FILE = "knowledge_base.index"
METADATA_FILE = "knowledge_base_meta.json"
SOURCE_DIR = "knowledge_base"
MODEL_NAME = "all-MiniLM-L6-v2" # Modelo leve e rápido

# Filtros
IGNORED_FILES = ["LICENSE", "README", "CONTRIBUTING", "CODE_OF_CONDUCT", "CHANGELOG", "SUMMARY"]
IGNORED_DIRS = ["banners", "images", "generic", "ai-assisted", "ai-prompts", "machine-learning"]
BANNED_TERMS = ["LLM", "GPT", "NEURAL", "TRAINING", "DATA-PREPARATION", "ARCHITECTURE", "MODEL"]

def is_safe_file(file_path):
    filename = os.path.basename(file_path)
    if any(blob in filename.upper() for blob in IGNORED_FILES): return False
    if any(bad_dir in file_path.lower() for bad_dir in IGNORED_DIRS): return False
    if any(ban in filename.upper() for ban in BANNED_TERMS): return False
    if "AI-" in filename or "Machine-Learning" in filename: return False
    return True

def chunk_text(text, chunk_size=1000, overlap=100):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

def build_database():
    print(f"🚀 Iniciando Indexação FAISS (Lightweight) da pasta '{SOURCE_DIR}'...")
    
    # Carrega modelo de embedding
    print("   -> Carregando modelo 'all-MiniLM-L6-v2' (pode demorar no 1º uso)...")
    model = SentenceTransformer(MODEL_NAME)
    
    documents = [] # Texto dos chunks
    metadatas = [] # {filename: ...}
    
    # Busca arquivos
    search_files = glob.glob(f"{SOURCE_DIR}/**/*.md", recursive=True)
    count_files = 0
    
    for file_path in search_files:
        if not is_safe_file(file_path):
            continue
            
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                
            chunks = chunk_text(content)
            for chunk in chunks:
                documents.append(chunk)
                metadatas.append({"filename": os.path.basename(file_path)})
                
            count_files += 1
            if count_files % 10 == 0:
                print(f"      Processados: {count_files} arquivos...")
                
        except Exception as e:
            print(f"      [ERRO] {file_path}: {e}")

    if not documents:
        print("❌ Nenhum documento válido encontrado!")
        return

    print(f"   -> Gerando Embeddings para {len(documents)} chunks...")
    embeddings = model.encode(documents, show_progress_bar=True)
    
    # Normaliza Vetores (para busca por cosseno funcionar bem com L2 distance)
    faiss.normalize_L2(embeddings)
    
    # Cria Índice FAISS
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatIP(dimension) # Inner Product (Cosseno se normalizado)
    index.add(embeddings)
    
    # Salva Disco
    faiss.write_index(index, INDEX_FILE)
    
    # Salva Metadados (Texto)
    with open(METADATA_FILE, 'w', encoding='utf-8') as f:
        json.dump({"documents": documents, "metadatas": metadatas}, f)
        
    print("="*60)
    print(f"✅ INDEXAÇÃO CONCLUÍDA!")
    print(f"   Arquivos: {count_files} | Chunks: {len(documents)}")
    print(f"   Index salvo em: {os.path.abspath(INDEX_FILE)}")
    print("="*60)

if __name__ == "__main__":
    build_database()

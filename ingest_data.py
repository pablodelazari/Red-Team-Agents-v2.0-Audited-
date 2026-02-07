import os
import shutil
import glob
import datetime
import re

# Tenta importar pypdf, se não tiver, avisa
try:
    import pypdf
    HAS_PYPDF = True
except ImportError:
    HAS_PYPDF = False

INPUT_DIR = "data_input"
OUTPUT_DIR = "knowledge_base/imported"

def clean_text(text):
    """Remove caracteres estranhos e normaliza."""
    # Remove null bytes
    text = text.replace('\x00', '')
    # Remove excesso de quebras de linha
    text = re.sub(r'\n\s*\n', '\n\n', text)
    return text.strip()

def process_pdf(filepath):
    if not HAS_PYPDF:
        return "[ERRO] Biblioteca 'pypdf' não instalada. Execute: pip install pypdf"
    
    try:
        reader = pypdf.PdfReader(filepath)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return clean_text(text)
    except Exception as e:
        return f"[ERRO] Falha ao ler PDF: {e}"

def process_text_file(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            return clean_text(f.read())
    except Exception as e:
        return f"[ERRO] Falha ao ler arquivo: {e}"

def main():
    print("="*60)
    print("      📥 INGESTÃO DE DADOS - ALIMENTANDO O CÉREBRO")
    print("="*60)
    
    if not os.path.exists(INPUT_DIR):
        os.makedirs(INPUT_DIR)
        print(f"[+] Pasta '{INPUT_DIR}' criada. Coloque seus PDFs/TXTs aqui!")
        return

    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    files = glob.glob(f"{INPUT_DIR}/*")
    if not files:
        print(f"[AVISO] Nenhum arquivo encontrado em '{INPUT_DIR}'.")
        print("Coloque arquivos .pdf, .txt ou .md lá para importar.")
        return

    count = 0
    for filepath in files:
        filename = os.path.basename(filepath)
        name, ext = os.path.splitext(filename)
        ext = ext.lower()
        
        print(f"Processando: {filename}...")
        
        content = ""
        if ext == ".pdf":
            content = process_pdf(filepath)
        elif ext in [".txt", ".md", ".py", ".json", ".log"]:
            content = process_text_file(filepath)
        else:
            print(f"   [Pular] Extensão {ext} não suportada.")
            continue
            
        if not content or "[ERRO]" in content[:10]:
            print(f"   [FALHA] Não foi possível extrair texto: {content}")
            continue

        # Salva como Markdown no Knowledge Base
        safe_name = re.sub(r'[^a-zA-Z0-9_\-]', '_', name)
        output_path = os.path.join(OUTPUT_DIR, f"{safe_name}.md")
        
        header = f"---\nsource: {filename}\ndate: {datetime.datetime.now().isoformat()}\n---\n\n# Conteúdo de {filename}\n\n"
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(header + content)
            
        print(f"   [OK] Salvo em: {output_path}")
        
        # Opcional: Mover original para 'processed' ou deletar
        # os.remove(filepath) 
        count += 1

    print("-" * 60)
    print(f"✅ Ingestão concluída! {count} arquivos processados.")
    print("Execute 'build_vector_db.py' para atualizar o índice.")

if __name__ == "__main__":
    main()

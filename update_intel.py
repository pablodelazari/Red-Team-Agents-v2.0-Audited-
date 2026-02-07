import os
import subprocess
import sys

# --- CONFIGURAÇÃO ---
BASE_DIR = "knowledge_base"
REPOS = [
    {
        "name": "PayloadsAllTheThings",
        "url": "https://github.com/swisskyrepo/PayloadsAllTheThings.git",
        "desc": "A Bíblia de Payloads (SQLi, XSS, RCE, etc)"
    },
    {
        "name": "HackTricks",
        "url": "https://github.com/carlospolop/hacktricks.git",
        "desc": "Metodologias de Hacking e Truques"
    },
    {
        "name": "PEASS-ng",
        "url": "https://github.com/peass-ng/PEASS-ng.git",
        "desc": "Scripts de Escalação de Privilégio (LinPEAS/WinPEAS)"
    },
    {
        "name": "SecLists",
        "url": "https://github.com/danielmiessler/SecLists.git",
        "desc": "Listas para Brute-Force (Usernames, Passwords, URL Fuzzing)"
    },
    {
        "name": "OWASP-CheatSheetSeries",
        "url": "https://github.com/OWASP/CheatSheetSeries.git",
        "desc": "Guias de Segurança Web (XSS, CSRF, REST Security)"
    },
    {
        "name": "MITRE-CTI",
        "url": "https://github.com/mitre/cti.git",
        "desc": "MITRE ATT&CK Framework (Táticas e Técnicas de Adversários)"
    },
    {
        "name": "LOLBAS",
        "url": "https://github.com/LOLBAS-Project/LOLBAS.git",
        "desc": "Living Off The Land Binaries (Essencial para Windows Red Team)"
    },
    {
        "name": "GTFOBins",
        "url": "https://github.com/GTFOBins/GTFOBins.github.io.git",
        "desc": "Bypass de segurança em Linux usando binários comuns"
    },
    {
        "name": "RedTeam-Tactics",
        "url": "https://github.com/mantvydasb/RedTeaming-Tactics-and-Techniques.git",
        "desc": "Manual de Campo para Operações Red Team"
    }
]

def check_git():
    """Verifica se o GIT está instalado."""
    try:
        subprocess.run(["git", "--version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        return True
    except FileNotFoundError:
        return False
    except subprocess.CalledProcessError:
        return False

def update_repo(repo_name, repo_url):
    """Clona ou Atualiza um repositório com segurança."""
    target_path = os.path.join(BASE_DIR, repo_name)
    
    print(f"\n[+] Processando: {repo_name}...")
    
    if os.path.exists(target_path):
        print(f"    -> Detectado. Atualizando (git pull)...")
        try:
            # git pull forçado (overwrite local changes)
            # Primeiro: fetch
            subprocess.run(["git", "fetch", "--all"], cwd=target_path, check=True)
            # Segundo: reset hard para origin/master (ou main)
            # Tenta descobrir o branch atual
            branch_cmd = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=target_path, capture_output=True, text=True)
            branch = branch_cmd.stdout.strip()
            
            subprocess.run(["git", "reset", "--hard", f"origin/{branch}"], cwd=target_path, check=True)
            print(f"    -> {repo_name} atualizado com sucesso (Reset Hard).")
        except Exception as e:
            print(f"    [ERRO] Falha ao atualizar {repo_name}: {e}")
    else:
        print(f"    -> Novo. Clonando (Download Otimizado)...")
        print(f"    -> {repo_url}")
        try:
            # --depth 1 garante que baixamos SÓ a versão mais recente, economizando GBs de histórico inútil
            subprocess.run(["git", "clone", "--depth", "1", repo_url, target_path], check=True)
            print(f"    -> {repo_name} baixado com sucesso.")
        except Exception as e:
            print(f"    [ERRO] Falha ao clonar {repo_name}: {e}")

def main():
    print("="*60)
    print("      🕵️  AGENTE DE INTELIGÊNCIA - ATUALIZADOR AUTOMÁTICO")
    print("="*60)
    
    if not check_git():
        print("\n[ERRO CRITICO] O 'git' não foi encontrado no sistema.")
        print("Por favor, instale o Git for Windows: https://git-scm.com/download/win")
        input("\nPressione ENTER para sair...")
        return

    # Criar pasta base
    if not os.path.exists(BASE_DIR):
        os.makedirs(BASE_DIR)
        print(f"\n[+] Pasta '{BASE_DIR}' criada.")

    print(f"\n[INFO] Iniciando download de {len(REPOS)} bases de conhecimento.")
    print("[INFO] Usando '--depth 1' para economizar espaço e banda.")
    
    for repo in REPOS:
        update_repo(repo["name"], repo["url"])
        
    print("\n" + "="*60)
    print("✅ PROCESSO CONCLUÍDO.")
    print(f"   Todo o conhecimento está salvo em: {os.path.abspath(BASE_DIR)}")
    print("="*60)
    input("\nPressione ENTER para fechar...")

if __name__ == "__main__":
    main()

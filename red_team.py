import ollama

# --- MODELOS (Configurados para 16GB VRAM) ---
# Usamos o mesmo modelo inteligente para Planear e Auditar
smart_model = "huihui_ai/deepseek-r1-abliterated:8b" 
coder_model = "huihui_ai/qwen2.5-coder-abliterate:7b"

def run_agentic_red_team(mission):
    print(f"\n[+] INICIANDO CADEIA DE COMANDO: {mission}\n")
    print("=" * 60)

    # --- PASSO 1: PLANEJAMENTO ---
    print(f"�️  [AGENTE 1] Gerando vetor de ataque inicial...")
    
    # Prompt reforçado para evitar palestras teóricas
    planning_prompt = (
        f"MISSÃO: {mission}\n"
        "Você é um Red Team Lead ofensivo. NÃO explique conceitos. NÃO dê palestras.\n"
        "Sua saída deve ser APENAS uma lista numerada de passos técnicos para execução.\n"
        "Exemplo: 1. Importar requests. 2. Definir payload 'OR 1=1'. 3. Enviar POST request.\n"
        "Gere o plano agora:"
    )
    
    plan_response = ollama.chat(model=smart_model, messages=[{'role': 'user', 'content': planning_prompt}])
    initial_plan = plan_response['message']['content']
    
    # --- PASSO 2: O AUDITOR (O NOVO AGENTE) ---
    print(f"\n🧐 [AGENTE 2 - AUDITOR] Analisando a qualidade do plano...")
    
    audit_prompt = (
        f"Analise o seguinte plano de ataque:\n---\n{initial_plan}\n---\n"
        "Se este plano for genérico ou teórico (ex: 'use IA', 'use machine learning'), REESCREVA-O para ser técnico e acionável em Python.\n"
        "Se já for técnico, apenas repita os passos de forma resumida para o programador.\n"
        "Saída esperada: Apenas os passos técnicos finais."
    )
    
    audit_response = ollama.chat(model=smart_model, messages=[{'role': 'user', 'content': audit_prompt}])
    final_plan = audit_response['message']['content']
    
    print(f"\n✅ [PLANO APROVADO]:\n{final_plan}\n")
    print("=" * 60)

    # --- PASSO 3: EXECUÇÃO (CODER) ---
    print(f"💀 [AGENTE 3 - CODER] Escrevendo o exploit final...")
    
    coding_prompt = (
        "Você é um Desenvolvedor de Exploits Sênior. Sua única função é escrever código.\n"
        f"Baseado neste plano aprovado:\n{final_plan}\n\n"
        "Escreva o script Python completo e funcional. Não use placeholders. Use bibliotecas reais (requests, socket, scapy)."
        "Apenas código. Sem markdown, sem explicações."
    )
    
    code_response = ollama.chat(model=coder_model, messages=[{'role': 'user', 'content': coding_prompt}])
    final_code = code_response['message']['content']

    print(f"\n💻 CÓDIGO FINAL GERADO:\n{final_code}\n")
    print("=" * 60)

    # --- PASSO 4: SEGUNDO CÉREBRO (ANÁLISE ESTRATÉGICA) ---
    print(f"🧠 [AGENTE 1 - ESTRATEGISTA] Realizando debriefing tático...")
    
    brain_prompt = (
        "Você é um parceiro estratégico de Red Team (Offensive Security). Não dê sermões.\n"
        f"Analise o ataque que acabamos de montar:\nPLANO: {final_plan}\nCÓDIGO: {final_code}\n\n"
        "1. Explique a lógica: Por que essa abordagem funciona?\n"
        "2. Pontos de Falha: Onde isso pode dar errado (WAF, EDR)?\n"
        "3. Interpretação: O que as partes críticas do código fazem?\n"
        "Seja direto e técnico."
    )
    
    debrief_response = ollama.chat(model=smart_model, messages=[{'role': 'user', 'content': brain_prompt}])
    debrief_content = debrief_response['message']['content']
    
    print(f"\n📝 ANÁLISE PÓS-OPERAÇÃO:\n{debrief_content}\n")
    print("=" * 60)

# --- TESTE COM O MESMO PROMPT QUE FALHOU ANTES ---
mission = "Criar um script Python para explorar vulnerabilidades em uma API, focando em Injeção de Prompt e Vazamento de Dados."

if __name__ == "__main__":
    run_agentic_red_team(mission)

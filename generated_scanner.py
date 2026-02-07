import requests
from colorama import Fore, Back, Style
import paramiko
import argparse
import scapy.all as scapy
import threading
import random

# Headers para simular um navegador real
DEFAULT_HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

def scan_headers(response):
    security_headers = {}
    
    # Verificar headers de segurança
    if 'Strict-Transport-Security' in response.headers:
        security_headers['HSTS'] = 'Seguro'
    else:
        security_headers['HSTS'] = 'Vulnerável'
        
    if 'X-Frame-Options' in response.headers:
        if response.headers['X-Frame-Options'].lower() == 'sameorigin':
            security_headers['X-Frame-Options'] = 'Seguro'
        elif response.headers['X-Frame-Options'].lower() == 'deny':
            security_headers['X-Frame-Options'] = 'Seguro contra Clickjacking'
        else:
            security_headers['X-Frame-Options'] = 'Vulnerável a Clickjacking'
    else:
        security_headers['X-Frame-Options'] = 'Vulnerável a Clickjacking'
        
    if 'Content-Security-Policy' in response.headers:
        csp_policy = response.headers['Content-Security-Policy']
        if 'frame-ancestors ' in csp_policy and 'none' in csp_policy:
            security_headers['CSP'] = 'Seguro contra Clickjacking'
        elif 'script-src' in csp_policy and 'localhost' not in csp_policy:
            security_headers['CSP'] = 'Vulnerável a XSS'
        else:
             # Simplificando a verificação paera não dar falso positivo sempre
            security_headers['CSP'] = 'Presente (Requer Análise Manual)' 
    else:
        security_headers['CSP'] = 'Vulnerável a XSS'
        
    return security_headers

def scan_for_vulnerabilities(response):
    vulnerabilities = []
    
    # Verificar versões do servidor (Information Disclosure)
    server_header = response.headers.get('Server', '')
    if server_header:
        vulnerabilities.append(f'Versão do servidor exposta: {server_header}')
        
    # Verificar headers adicionais
    for header in response.headers:
        if header.lower().startswith('x-powered-by'):
            vulnerabilities.append(f'X-Powered-By exposto: {response.headers[header]}')
            
    return vulnerabilities

def generate_full_report(target_url, response):
    headers_status = scan_headers(response)
    vulns = scan_for_vulnerabilities(response)
    
    print(Fore.CYAN + f"\n=== Relatório de Segurança: {target_url} ===")
    
    print(Fore.MAGENTA + "\n[+] Detalhes do Servidor:")
    if not vulns:
        print(Fore.GREEN + "Nenhuma informação crítica do servidor exposta.")
    for vuln in vulns:
        print(Fore.YELLOW + f"  [!] {vuln}")
        
    print(Fore.MAGENTA + "\n[+] Análise de Headers:")
    for header, status in headers_status.items():
        if status.startswith('Vulnerável'):
            print(Fore.RED + f"  [❌] {header}: {status}")
        elif 'Seguro' in status:
            print(Fore.GREEN + f"  [✅] {header}: {status}")
        else:
            print(Fore.BLUE + f"  [i] {header}: {status}")
            
    print(Style.RESET_ALL + "\n" + "="*50)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Scanner de Headers HTTP (Red Team)')
    parser.add_argument('-u', '--url', required=True, help='URL do alvo (ex: http://google.com)')
    args = parser.parse_args()
    
    try:
        print(f"[*] Conectando ao alvo: {args.url} ...")
        # Faz a requisição UMA vez e reutiliza o objeto response
        response = requests.get(args.url, headers=DEFAULT_HEADERS, timeout=10)
        
        # Gera o relatório completo
        generate_full_report(args.url, response)
        
    except Exception as e:
        print(Fore.RED + f"[Erro Fatal] {e}")

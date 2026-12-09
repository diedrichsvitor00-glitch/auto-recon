import requests
import socket

def buscar_subdominios(domain):
    print(f"[*] Consultando certificados públicos (crt.sh) para {domain}...")
    
    # Endereço da API pública que lista os certificados do domínio
    url = f"https://crt.sh/?q=%.{domain}&output=json"
    subdominios_encontrados = set() # 'set' evita nomes repetidos

    try:
        # Faz o pedido na internet (espera no máximo 30 segundos)
        resposta = requests.get(url, timeout=30)
        
        if resposta.status_code == 200:
            dados = resposta.json()
            for item in dados:
                nome = item['name_value'].lower()
                # Às vezes vêm vários nomes separados por quebra de linha
                for sub in nome.split('\n'):
                    # Ignora curingas (*.site.com) e garante que pertence ao alvo
                    if not sub.startswith('*') and sub.endswith(domain):
                        subdominios_encontrados.add(sub.strip())
        else:
            print(f"[!] O site crt.sh retornou erro: {resposta.status_code}")

    except Exception as erro:
        print(f"[!] Falha ao conectar no crt.sh: {erro}")

    # Agora vamos filtrar apenas os que realmente existem na internet (Resolução DNS)
    subdominios_validos = []
    print(f"[*] Verificando quais dos {len(subdominios_encontrados)} subdomínios possuem IP ativo...")

    for sub in subdominios_encontrados:
        try:
            ip = socket.gethostbyname(sub) # Tenta descobrir o IP do subdomínio
            subdominios_validos.append({"subdominio": sub, "ip": ip})
        except socket.gaierror:
            # Se der erro, o subdomínio não existe mais na internet e nós ignoramos
            pass

    return subdominios_validos
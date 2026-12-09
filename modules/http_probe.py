import requests
import urllib3

# Desativa avisos de certificados SSL inválidos/expirados no terminal
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def verificar_http(lista_subdominios):
    print("\n[*] Testando servidores Web (HTTP/HTTPS)...")
    headers = {'User-Agent': 'Mozilla/5.0'}

    for item in lista_subdominios:
        sub = item['subdominio']
        item['web'] = [] # Cria uma lista vazia para guardar as URLs ativas

        # Testa primeiro HTTPS (seguro) e depois HTTP (comum)
        for protocolo in ['https', 'http']:
            url = f"{protocolo}://{sub}"
            try:
                # verify=False ignora erros de certificado SSL
                # allow_redirects=False pega o status real sem pular para outro site
                resposta = requests.get(url, headers=headers, timeout=5, verify=False, allow_redirects=False)
                status = resposta.status_code
                print(f"  [+] {url} -> Status: {status}")
                item['web'].append({'url': url, 'status': status})
            except requests.RequestException:
                # Se não responder naquele protocolo, apenas ignora e segue
                pass

    return lista_subdominios

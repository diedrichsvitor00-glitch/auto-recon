import socket

def escanear_portas(lista_subdominios):
    print("\n[*] Iniciando scan de portas nos IPs únicos...")
    
    # Portas mais comuns (FTP, SSH, Telnet, HTTP, HTTPS, HTTP-Alt)
    portas_alvo = [21, 22, 23, 80, 443, 8080, 8443]
    
    # Filtra IPs únicos usando 'set' para evitar trabalho repetido
    ips_unicos = set(item['ip'] for item in lista_subdominios)
    resultados_portas = {}

    for ip in ips_unicos:
        print(f"  [>] Escaneando IP: {ip}")
        abertas = []
        
        for porta in portas_alvo:
            # Cria um socket IPv4 (AF_INET) usando TCP (SOCK_STREAM)
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1.5) # Espera no máximo 1.5 segundos por porta
            
            # connect_ex retorna 0 se a porta estiver aberta
            resultado = sock.connect_ex((ip, porta))
            if resultado == 0:
                print(f"      -> Porta {porta}/TCP ABERTA")
                abertas.append(porta)
            
            sock.close() # Sempre fecha a conexão para liberar memória
            
        resultados_portas[ip] = abertas

    # Associa as portas abertas de volta a cada subdomínio
    for item in lista_subdominios:
        ip_atual = item['ip']
        item['portas_abertas'] = resultados_portas.get(ip_atual, [])

    return lista_subdominios

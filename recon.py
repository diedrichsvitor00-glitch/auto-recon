import argparse
import json
import os
from modules.subdomains import buscar_subdominios
from modules.http_probe import verificar_http
from modules.port_scanner import escanear_portas


def main():
    parser = argparse.ArgumentParser(
        description="Auto-Recon: Ferramenta automatizada de reconhecimento de alvos."
    )
    parser.add_argument("-d", "--domain", required=True, help="Domínio alvo (ex: example.com)")
    parser.add_argument("-o", "--output", help="Nome do arquivo de saída (ex: relatorio.json)")

    args = parser.parse_args()
    alvo = args.domain

    print(f"[+] Iniciando reconhecimento completo no alvo: {alvo}\n")

    # Passo 1: Descobrir subdomínios e IPs
    resultados = buscar_subdominios(alvo)

    if resultados:
        # Passo 2: Testar servidores Web nos subdomínios ativos
        resultados = verificar_http(resultados)

        # Passo 3: Escanear portas nos IPs descobertos
        resultados = escanear_portas(resultados)

        # Passo 4: Salvar relatório em JSON
        os.makedirs("output", exist_ok=True)  # Cria a pasta 'output' se não existir
        nome_arquivo = args.output if args.output else f"{alvo}.json"
        caminho_completo = os.path.join("output", nome_arquivo)

        with open(caminho_completo, "w", encoding="utf-8") as arquivo:
            json.dump(resultados, arquivo, indent=4, ensure_ascii=False)

        print(f"\n[✔] Reconhecimento finalizado! Relatório salvo em: {caminho_completo}")
    else:
        print("\n[!] Nenhum subdomínio ativo encontrado para continuar.")


if __name__ == "__main__":
    main()

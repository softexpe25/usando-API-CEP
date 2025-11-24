import requests
import io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8') # organiza exibição de caracteres especiais na saída de erros e avisos do programa.
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8') # garante exibição de caracteres especiais

# 1. CEP que desejamos consultar (o "parâmetro")
cep_consulta = "52120000" 

# 2. Constrói a URL dinamicamente
# O CEP é inserido no final da URL base
url_api = f"https://brasilapi.com.br/api/cep/v1/{cep_consulta}"

# 3. Faz a Requisição GET
try:
    response = requests.get(url_api)

    # 4. Verifica o Status da Resposta
    if response.status_code == 200:
        dados_cep = response.json()

        # 5. Exibe os Resultados
        print("✅ Dados encontrados para o CEP:", cep_consulta)
        print("-" * 35)
        print(f"Estado (UF): {dados_cep['state']}")
        print(f"Cidade: {dados_cep['city']}")
        print(f"Rua: {dados_cep['street']}")
        print(f"Bairro: {dados_cep['neighborhood']}")

    elif response.status_code == 404:
        # Erro comum se o CEP não for encontrado
        print(f"❌ Erro 404: O CEP {cep_consulta} não foi encontrado na base de dados.")
    else:
        # Outros erros (500, etc.)
        print(f"❌ Erro na requisição. Status code: {response.status_code}")

except requests.exceptions.RequestException as e:
    print(f"❌ Erro de conexão: {e}")
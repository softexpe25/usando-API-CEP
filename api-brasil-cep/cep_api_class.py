import requests
import io, sys

# Garante que a saída (prints) e erros (sys.stderr) sejam exibidos com UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8') # garante exibição de caracteres especiais na saída de erros e avisos do programa.
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8') # garante exibição de caracteres especiais

class BrasilAPIConsulta:
    """
    Classe para consultar diferentes endpoints da Brasil API.
    """
    def __init__(self):
        # Atributo: URL base da API
        self.base_url = "https://brasilapi.com.br/api/"

    def consultar_cep(self, cep: str):
        """
        Consulta informações de um CEP específico.
        :param cep: O número do CEP a ser consultado (string).
        :return: Dicionário Python com os dados do CEP ou None em caso de erro.
        """
        # Constrói o endpoint completo
        url_completa = f"{self.base_url}cep/v1/{cep}"

        print(f"Buscando dados para o CEP: {cep}...")

        try:
            # Faz a requisição GET
            response = requests.get(url_completa)
            
            # Verifica o status
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 404:
                print(f"❌ Erro 404: CEP {cep} não encontrado.")
                return None
            else:
                print(f"❌ Erro na requisição. Status: {response.status_code}")
                return None

        except requests.exceptions.RequestException as e:
            print(f"❌ Erro de conexão: {e}")
            return None

# -----------------------------------------------------------------
## 🚀 Uso da Classe (Objeto e Execução)
# -----------------------------------------------------------------

# 1. Cria o OBJETO (instância) da classe
api = BrasilAPIConsulta()

# 2. Define o parâmetro
cep_para_consulta = "52120000" 

# 3. Chama o MÉTODO do objeto
dados = api.consultar_cep(cep_para_consulta)

# 4. Exibe o resultado de forma organizada
if dados:
    print("\n✅ Consulta Finalizada com Sucesso!")
    print("-" * 35)
    print(f"CEP: {dados.get('cep')}")
    print(f"Cidade: {dados.get('city')}")
    print(f"Estado (UF): {dados.get('state')}")
    print(f"Rua: {dados.get('street')}")
    print(f"Bairro: {dados.get('neighborhood')}")
else:
    print("\nConsulta falhou ou o CEP é inválido.")
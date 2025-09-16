import os                            # Biblioteca para interagir com o sistema operacional (usado para listar diretórios)
import random                        # Biblioteca para geração de números aleatórios
from xmlrpc.server import SimpleXMLRPCServer  # Importa a implementação do servidor XML-RPC do Python

def getNumeroSorte():
    # docstring 
    """Retorna um número aleatório entre 0 e 1000.
    Esta função será acessível remotamente como um RPC."""
    return random.randint(0, 1000)   # Gera e retorna um número inteiro aleatório entre 0 e 1000

def getSoma(a, b):
    """Soma dois números e retorna o resultado.
    Esta função será acessível remotamente como um RPC."""
    return (int(a)+int(b))           # Converte os parâmetros para inteiros e retorna a soma

def listarDiretorio(dir):
    """Lista os arquivos e diretórios em um caminho especificado.
    Esta função será acessível remotamente como um RPC."""
    return os.listdir(dir)           # Retorna uma lista com nomes de arquivos e diretórios no caminho especificado

def salvarArquivo(arqEmBase64, nomeArquivo):
    """Salva um arquivo enviado em formato Base64.
    Esta função será acessível remotamente como um RPC."""
    with open('new_'+nomeArquivo, "wb") as file:  # Abre um arquivo para escrita binária
        file.write(arqEmBase64.data)  # Escreve os dados binários no arquivo
        return True                     # Retorna True para indicar sucesso

# Configuração e inicialização do servidor RPC

# Cria uma instância do servidor XML-RPC na porta 8000 da máquina local
#stubs do servidor
servidorRPC = SimpleXMLRPCServer(("localhost", 8000))
print("Listening on port 8000...")   # Mensagem indicando que o servidor está em execução e aguardando conexões

# Registra as funções definidas acima como métodos RPC disponíveis para chamada remota
servidorRPC.register_function(getNumeroSorte, "getNumeroSorte")   # Registra a função getNumeroSorte com o mesmo nome como RPC
servidorRPC.register_function(getSoma, "getSoma")                 # Registra a função getSoma com o mesmo nome como RPC
servidorRPC.register_function(listarDiretorio, "listarDiretorio") # Registra a função listarDiretorio com o mesmo nome como RPC
servidorRPC.register_function(salvarArquivo, "salvarArquivo")     # Registra a função salvarArquivo com o mesmo nome como RPC

# Inicia o loop infinito do servidor que ficará aguardando e processando requisições RPC
servidorRPC.serve_forever()               # O servidor continuará em execução até ser interrompido manualmente

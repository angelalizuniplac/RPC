import os                 # Biblioteca para interagir com o sistema operacional (usado para verificar arquivos)
import xmlrpc.client      # Biblioteca cliente para comunicação XML-RPC

# Criação do proxy que representa a conexão com o servidor RPC
# O "with" garante que os recursos sejam liberados adequadamente após o uso
# Abre um recurso e garante que ele será fechado automaticamente, mesmo se acontecer algum erro durante o uso.

# ServerProxy é a classe que implementa o stub do cliente no modelo RPC
with xmlrpc.client.ServerProxy("http://localhost:8000/") as proxyServidor:


    # função remota getNumeroSorte()
    print('\n<<<<< teste função getNumeroSorte() >>>>>>>>>')
    # Chama o método remoto getNumeroSorte() como se fosse local e formata a saída
    print("Seu número da sorte é: {0}.".format(proxyServidor.getNumeroSorte()))

    # função remota getSoma()
    print('\n<<<<< teste função getSoma() >>>>>>>>>')
    # Solicita e lê dois números do usuário, separando-os pelo espaço
    a, b = input("Infome dois inteiros, separados por espaço: ").split(' ')
    # Chama o método remoto getSoma() passando os parâmetros informados
    print("{0} + {1} = {2}".format(a, b, proxyServidor.getSoma(a, b)))

    # função remota listarDiretorio()
    print('\n<<<<< teste função listarDiretorio() >>>>>>>>>')
    # Solicita ao usuário o caminho do diretório a ser listado
    diretorio = input("Indique um diretório que deseje listar: ").strip()
    # Chama o método remoto listarDiretorio() que executará no servidor
    print(proxyServidor.listarDiretorio(diretorio))

    # função remota salvarArquivo()
    print('\n<<<<< teste função salvarArquivo() >>>>>>>>>')
    # Solicita ao usuário o nome do arquivo a ser enviado ao servidor
    nomeArquivo = input("Indique um nome de arquivo: ").strip()
    # Verifica se o arquivo existe no diretório informado anteriormente
    if nomeArquivo in os.listdir(diretorio):
        # Abre o arquivo em modo binário para leitura
        with open(diretorio+'/'+nomeArquivo, "rb") as file:
            # Converte o conteúdo do arquivo para o formato Binary do XML-RPC
            # Isso é necessário pois XML-RPC não suporta dados binários diretamente
            #obs.: devem ser codificados em base64 automaticamente durante a transmissão
            arqEmBase64 = xmlrpc.client.Binary(file.read())
        # Chama o método remoto salvarArquivo() para armazenar
        resultado = proxyServidor.salvarArquivo(arqEmBase64, nomeArquivo)
        print("Arquivo salvo no servidor! {0}".format(resultado))
    else:
        # Exibe mensagem de erro se o arquivo não for encontrado
        print('Arquivo não encontrado!')
    
    # Ao sair do bloco "with", a conexão com o servidor é encerrada automaticamente


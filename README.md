# Projeto XML-RPC - Sistema Cliente-Servidor

Este projeto demonstra a utilização da biblioteca XML-RPC nativa do Python para implementar um sistema de comunicação remota entre cliente e servidor usando o protocolo XML-RPC.

## 📋 Pré-requisitos

- Python 3.6 ou superior
- Bibliotecas nativas do Python (xmlrpc.client, xmlrpc.server, os, random)

## 🔧 Instalação

Este projeto utiliza apenas bibliotecas nativas do Python, portanto **não é necessário instalar dependências adicionais**.

## 📁 Arquivos do Projeto

- `RpcServidorPython.py` - Servidor XML-RPC que expõe funções remotas
- `RpcClientePython.py` - Cliente que consome as funções remotas via XML-RPC

## 🚀 Como Executar

### 1. Iniciar o Servidor

Execute o servidor XML-RPC em um terminal:

```bash
python RpcServidorPython.py
```

O servidor iniciará na porta 8000 e exibirá a mensagem "Listening on port 8000...". Mantenha este terminal aberto.

### 2. Executar o Cliente

Em um novo terminal, execute o cliente:

```bash
python RpcClientePython.py
```

## 🎯 Funcionalidades

O sistema oferece as seguintes funcionalidades através do cliente:

1. **getNumeroSorte()** - Gera um número aleatório entre 0 e 1000
2. **getSoma(a, b)** - Soma dois números inteiros fornecidos pelo usuário
3. **listarDiretorio(dir)** - Lista o conteúdo de um diretório especificado
4. **salvarArquivo(arquivo, nome)** - Envia um arquivo do cliente para o servidor

## 📝 Observações Técnicas

- **Protocolo**: Utiliza XML-RPC sobre HTTP na porta 8000
- **Prefixo de arquivos**: Arquivos salvos no servidor recebem o prefixo "new_"
- **Gerenciamento de conexão**: O cliente utiliza context manager (`with`) para garantir fechamento adequado da conexão

### Características:
- **Porta fixa**: Servidor executa na porta 8000 (localhost)
- **Sem dependências**: Utiliza apenas bibliotecas padrão do Python

## 🛠️ Estrutura do Código

- **Servidor**: Define funções Python regulares e as registra como métodos RPC
- **Cliente**: Usa `ServerProxy` para criar conexão e chamar métodos remotos
- **Serialização**: XML-RPC gerencia automaticamente a conversão de dados

## 🚦 Possiveis problemas

- **Porta ocupada**: Se a porta 8000 estiver em uso, modifique no código do servidor
- **Conexão recusada**: Certifique-se de que o servidor está executando antes do cliente
- **Arquivo não encontrado**: Verifique se o caminho e nome do arquivo estão corretos, o arquivo deve estar no mesmo diretorio que foi listado
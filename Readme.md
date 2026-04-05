## Projeto Cliente Python Puro ##
--------------------------------------
## Visão Geral ##

+O projeto tem como objetivo o desenvolvimento de um sistema de gerenciamento de tarefas (To-Do List), utilizando uma arquitetura cliente-servidor. A aplicação foi construída inteiramente em Python, sem o uso de frameworks externos, conforme os requisitos estabelecidos.

O sistema é composto por três componentes principais: o backend (servidor), o banco de dados e o cliente em linha de comando. O backend é responsável por receber e processar requisições HTTP, implementando uma API REST que permite a manipulação das tarefas. Para isso, foi utilizada a biblioteca padrão http.server, garantindo uma implementação leve e direta das operações HTTP

## Autoria ##

.João Victor Lopes De Araújo 01819184

.Matheus Rocha Sinfronio 01809730

.Paulo Vinicius Dias Do Nascimento 01789897

## Como executar ##

Você deve abrir o Power Shell e navegar até onde o diretório está localizado, após isso você deve executar o seguinte comando para gerar o banco de dados em sqllite: python create_db.py, em seguida execute o servidor backend: python  server.py, você deve instalar as dependências do cliente usando pip install requests, após isso você podera rodar o codigo usando python cliente.py
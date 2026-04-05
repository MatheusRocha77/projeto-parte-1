import requests

URL = "http://localhost:8000"

def criar():
    titulo = input("Título: ")
    descricao = input("Descrição: ")

    r = requests.post(f"{URL}/tasks", json={
        "titulo": titulo,
        "descricao": descricao
    })

    print(r.json())

def listar():
    r = requests.get(f"{URL}/tasks")
    print(r.json())

def ver():
    id = input("ID: ")
    r = requests.get(f"{URL}/tasks/{id}")
    print(r.json())

def atualizar():
    id = input("ID: ")
    status = input("Novo status: ")

    r = requests.put(f"{URL}/tasks/{id}", json={
        "status": status
    })

    print(r.json())

def deletar():
    id = input("ID: ")
    r = requests.delete(f"{URL}/tasks/{id}")
    print(r.json())

while True:
    print("\n1 Criar\n2 Listar\n3 Ver\n4 Atualizar\n5 Deletar\n0 Sair")
    op = input("Escolha: ")

    if op == "1":
        criar()
    elif op == "2":
        listar()
    elif op == "3":
        ver()
    elif op == "4":
        atualizar()
    elif op == "5":
        deletar()
    elif op == "0":
        break
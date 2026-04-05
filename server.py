from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import sqlite3

DB = "tarefas.db"

def conectar():
    return sqlite3.connect(DB)

class Servidor(BaseHTTPRequestHandler):

    def _resposta(self, status=200):
        self.send_response(status)
        self.send_header("Content-type", "application/json")
        self.end_headers()

    def do_GET(self):
        conn = conectar()
        cursor = conn.cursor()

        if self.path == "/tasks":
            cursor.execute("SELECT * FROM tarefas")
            dados = cursor.fetchall()

            tarefas = []
            for t in dados:
                tarefas.append({
                    "id": t[0],
                    "titulo": t[1],
                    "descricao": t[2],
                    "status": t[3],
                    "criado_em": t[4]
                })

            self._resposta()
            self.wfile.write(json.dumps(tarefas).encode())

        elif self.path.startswith("/tasks/"):
            task_id = self.path.split("/")[-1]

            cursor.execute("SELECT * FROM tarefas WHERE id=?", (task_id,))
            t = cursor.fetchone()

            if t:
                self._resposta()
                self.wfile.write(json.dumps({
                    "id": t[0],
                    "titulo": t[1],
                    "descricao": t[2],
                    "status": t[3],
                    "criado_em": t[4]
                }).encode())
            else:
                self._resposta(404)
                self.wfile.write(json.dumps({"erro": "Não encontrada"}).encode())

        conn.close()

    def do_POST(self):
        if self.path == "/tasks":
            tamanho = int(self.headers['Content-Length'])
            dados = json.loads(self.rfile.read(tamanho))

            conn = conectar()
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO tarefas (titulo, descricao) VALUES (?, ?)",
                (dados["titulo"], dados.get("descricao", ""))
            )

            conn.commit()
            conn.close()

            self._resposta(201)
            self.wfile.write(json.dumps({"msg": "Criado"}).encode())

    def do_PUT(self):
        if self.path.startswith("/tasks/"):
            task_id = self.path.split("/")[-1]

            tamanho = int(self.headers['Content-Length'])
            dados = json.loads(self.rfile.read(tamanho))

            conn = conectar()
            cursor = conn.cursor()

            cursor.execute(
                "UPDATE tarefas SET status=? WHERE id=?",
                (dados["status"], task_id)
            )

            conn.commit()
            conn.close()

            self._resposta()
            self.wfile.write(json.dumps({"msg": "Atualizado"}).encode())

    def do_DELETE(self):
        if self.path.startswith("/tasks/"):
            task_id = self.path.split("/")[-1]

            conn = conectar()
            cursor = conn.cursor()

            cursor.execute("DELETE FROM tarefas WHERE id=?", (task_id,))
            conn.commit()
            conn.close()

            self._resposta()
            self.wfile.write(json.dumps({"msg": "Deletado"}).encode())


def run():
    servidor = HTTPServer(("localhost", 8000), Servidor)
    print("Servidor rodando em http://localhost:8000")
    servidor.serve_forever()

if __name__ == "__main__":
    run()
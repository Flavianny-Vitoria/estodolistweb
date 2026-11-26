
from flask import Flask, render_template, request, session, redirect, flash
from datetime import date
from database import consultar_tarefas, inserir_tarefa

app = Flask(__name__)
app.secret_key = 'senai'

ADMIN_EMAIL = 'flavyl@admin.com'
ADMIN_SENHA = '12345'

CATEGORIAS = ["Escola", "Trabalho", "Projetos", "Pessoal", "Saúde", "Outros"]


# ---------------------------------------------------------
# Validar tarefa
# ---------------------------------------------------------
def validar_tarefa(nome, descricao, categoria, prazo, prioridade):
    erros = []

    if len(nome) < 5 or len(nome) > 30 or nome.isdigit():
        erros.append("Nome: de 5 a 30 caracteres, não só números.")

    if len(descricao) > 100:
        erros.append("Descrição: no máximo 100 caracteres.")

    if len(categoria) < 5 or len(categoria) > 30 or categoria.isdigit():
        erros.append("Categoria: de 5 a 30 caracteres, não só números.")

    if prioridade not in ("ALTA", "MEDIA", "BAIXA"):
        erros.append("Prioridade inválida.")

    try:
        data_prazo = date.fromisoformat(prazo)

        if data_prazo < date.today():
            erros.append("Prazo: a data não pode ser no passado.")

    except (ValueError, TypeError):
        erros.append("Prazo: informe uma data válida.")

    return erros


# ---------------------------------------------------------
# Adicionar tarefa
# ---------------------------------------------------------
@app.route("/adicionar", methods=["GET", "POST"])
def adicionar():

    if request.method == "GET":
        return render_template(
            "formulario.html",
            categorias=CATEGORIAS,
            dados={},
            erros=[]
        )

    # POST: ler os dados do formulário
    nome_tarefa = request.form.get("nome_tarefa", "").strip()
    descricao = request.form.get("descricao", "").strip()
    categoria = request.form.get("categoria", "").strip()
    data_prazo = request.form.get("data_prazo", "")
    prioridade = request.form.get("prioridade", "")

    # Validar os dados
    erros = validar_tarefa(
        nome_tarefa,
        descricao,
        categoria,
        data_prazo,
        prioridade
    )

    if erros:
        return render_template(
            "formulario.html",
            categorias=CATEGORIAS,
            dados=request.form,
            erros=erros
        )

    # Salvar tarefa no banco
    if inserir_tarefa(
        nome_tarefa,
        descricao,
        categoria,
        data_prazo,
        prioridade
    ):
        flash("Tarefa adicionada com sucesso!")
        return redirect("/")

    else:
        flash("Não foi possível salvar. Confira a conexão com o banco.")
        return redirect("/adicionar")


# ---------------------------------------------------------
# Página inicial
# ---------------------------------------------------------
@app.route("/")
def home():
    tarefas = consultar_tarefas()
    return render_template("index.html", tarefas=tarefas)


# ---------------------------------------------------------
# Login
# ---------------------------------------------------------
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "GET":
        return render_template("login.html")

    email = request.form.get("email")
    senha = request.form.get("senha")

    if email == ADMIN_EMAIL and senha == ADMIN_SENHA:
        session["logado"] = True
        return redirect("/")

    else:
        return render_template(
            "login.html",
            msgerro="E-mail ou senha incorretos"
        )


# ---------------------------------------------------------
# Executar aplicação
# ---------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True, port=5000)

from flask import Flask, render_template, request, redirect, session
from database import criar_banco, cadastrar_cliente, buscar_cliente, listar_servicos, criar_agendamento, listar_agendamentos

app = Flask(__name__)
app.secret_key = "cabeleleila"

criar_banco()


@app.route("/")
def inicio():
    if "id" not in session:
        return redirect("/login")
    return render_template("inicio.html", nome=session["nome"], servicos=listar_servicos())


@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        nome = request.form["nome"]
        telefone = request.form["telefone"]
        senha = request.form["senha"]
        cadastrar_cliente(nome, telefone, senha)
        return redirect("/login")
    return render_template("cadastro.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        nome = request.form["nome"]
        senha = request.form["senha"]
        cliente = buscar_cliente(nome, senha)
        if cliente is None:
            return render_template("login.html", erro="Nome ou senha incorretos")
        session["id"] = cliente[0]
        session["nome"] = cliente[1]
        return redirect("/")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


@app.route("/agendar", methods=["GET", "POST"])
def agendar():
    if request.method == "POST":
        data = request.form["data"]
        horario = request.form["horario"]
        servicos = request.form.getlist("servicos")
        criar_agendamento(session["id"], data, horario, servicos)
        return redirect("/")
    return render_template("agendar.html", servicos=listar_servicos())


@app.route("/historico")
def historico():
    inicio = request.args.get("inicio")
    fim = request.args.get("fim")
    agendamentos = []
    if inicio and fim:
        agendamentos = listar_agendamentos(session["id"], inicio, fim)
    return render_template("historico.html", agendamentos=agendamentos)


if __name__ == "__main__":
    app.run(debug=True)

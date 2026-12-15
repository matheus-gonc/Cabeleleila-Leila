import sqlite3


def criar_banco():
    conexao = sqlite3.connect("salao.db")
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome VARCHAR(100) NOT NULL UNIQUE,
            telefone VARCHAR(20) NOT NULL,
            senha VARCHAR(100) NOT NULL,
            perfil VARCHAR(10) NOT NULL DEFAULT 'cliente'
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS servicos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome VARCHAR(100) NOT NULL UNIQUE,
            preco DECIMAL(10,2) NOT NULL,
            duracao INT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS agendamentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INT NOT NULL,
            data DATE NOT NULL,
            horario VARCHAR(5) NOT NULL,
            status VARCHAR(20) NOT NULL DEFAULT 'pendente',
            FOREIGN KEY (cliente_id) REFERENCES clientes(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS agendamento_servicos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            agendamento_id INT NOT NULL,
            servico_id INT NOT NULL,
            status VARCHAR(20) NOT NULL DEFAULT 'pendente',
            FOREIGN KEY (agendamento_id) REFERENCES agendamentos(id),
            FOREIGN KEY (servico_id) REFERENCES servicos(id)
        )
    """)

    cursor.execute("INSERT OR IGNORE INTO servicos (nome, preco, duracao) VALUES ('Corte', 50.00, 40)")
    cursor.execute("INSERT OR IGNORE INTO servicos (nome, preco, duracao) VALUES ('Escova', 40.00, 30)")
    cursor.execute("INSERT OR IGNORE INTO servicos (nome, preco, duracao) VALUES ('Coloração', 120.00, 90)")
    cursor.execute("INSERT OR IGNORE INTO servicos (nome, preco, duracao) VALUES ('Manicure', 30.00, 40)")
    cursor.execute("INSERT OR IGNORE INTO servicos (nome, preco, duracao) VALUES ('Pedicure', 35.00, 40)")
    cursor.execute("INSERT OR IGNORE INTO clientes (id, nome, telefone, senha) VALUES (1, 'a', 'a', 'a')")

    conexao.commit()
    conexao.close()


def cadastrar_cliente(nome, telefone, senha):
    conexao = sqlite3.connect("salao.db")
    cursor = conexao.cursor()
    cursor.execute("INSERT INTO clientes (nome, telefone, senha) VALUES (?, ?, ?)", (nome, telefone, senha))
    conexao.commit()
    conexao.close()


def buscar_cliente(nome, senha):
    conexao = sqlite3.connect("salao.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT id, nome, perfil FROM clientes WHERE nome = ? AND senha = ?", (nome, senha))
    cliente = cursor.fetchone()
    conexao.close()
    return cliente


def listar_servicos():
    conexao = sqlite3.connect("salao.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM servicos")
    servicos = cursor.fetchall()
    conexao.close()
    return servicos


def criar_agendamento(cliente_id, data, horario, servicos):
    conexao = sqlite3.connect("salao.db")
    cursor = conexao.cursor()
    cursor.execute("INSERT INTO agendamentos (cliente_id, data, horario) VALUES (?, ?, ?)", (cliente_id, data, horario))
    agendamento_id = cursor.lastrowid
    for servico_id in servicos:
        cursor.execute("INSERT INTO agendamento_servicos (agendamento_id, servico_id) VALUES (?, ?)", (agendamento_id, servico_id))
    conexao.commit()
    conexao.close()


def listar_agendamentos(cliente_id, inicio, fim):
    conexao = sqlite3.connect("salao.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM agendamentos WHERE cliente_id = ? AND data BETWEEN ? AND ?", (cliente_id, inicio, fim))
    agendamentos = cursor.fetchall()
    conexao.close()
    return agendamentos


def buscar_servicos_do_agendamento(agendamento_id):
    conexao = sqlite3.connect("salao.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT servicos.nome, servicos.preco FROM agendamento_servicos JOIN servicos ON agendamento_servicos.servico_id = servicos.id WHERE agendamento_servicos.agendamento_id = ?", (agendamento_id,))
    servicos = cursor.fetchall()
    conexao.close()
    return servicos


def buscar_agendamento(id):
    conexao = sqlite3.connect("salao.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM agendamentos WHERE id = ?", (id,))
    agendamento = cursor.fetchone()
    conexao.close()
    return agendamento


def alterar_agendamento(id, data, horario):
    conexao = sqlite3.connect("salao.db")
    cursor = conexao.cursor()
    cursor.execute("UPDATE agendamentos SET data = ?, horario = ? WHERE id = ?", (data, horario, id))
    conexao.commit()
    conexao.close()


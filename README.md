# Cabeleleila Leila

Sistema de agendamento online para o salão de beleza da Leila, feito para o teste prático da DSIN.

## Funcionalidades

- Cadastro e login de clientes (nome, telefone e senha).
- Lista de serviços do salão com preço e duração.
- Agendamento de um ou mais serviços, com data e horário.
- Histórico de agendamentos filtrado por período.
- Detalhes de cada agendamento, com os serviços e o valor total.
- Alteração da data e do horário de um agendamento.

## Tecnologias utilizadas

- **Python 3**: linguagem do projeto.
- **Flask**: framework web, usado para criar as rotas (`app.py`).
- **SQLite**: banco de dados em arquivo (`salao.db`), acessado com a biblioteca `sqlite3`, que já vem com o Python (`database.py`).
- **HTML com Jinja**: páginas do sistema (pasta `templates`).
- **CSS**: visual das páginas (`static/style.css`).

## Como rodar o projeto (Windows)

### 1. Instalar o Python

Baixe e instale o Python em https://www.python.org/downloads/.
Na instalação, marque a opção **"Add Python to PATH"**.

### 2. Baixar o projeto

```
git clone https://github.com/matheus-gonc/Cabeleleila-Leila.git
cd Cabeleleila-Leila
```

Ou baixe o ZIP pelo GitHub (botão **Code > Download ZIP**), extraia e abra a pasta no editor de código ou terminal.

### 3. Criar e ativar o ambiente virtual

```
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Se o PowerShell bloquear a ativação, rode este comando uma vez e tente de novo:

```
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Com o ambiente ativo, aparece `(venv)` no começo da linha do terminal.

### 4. Instalar o Flask

```
python -m pip install flask
```

Use sempre `python -m pip` em vez de só `pip`. Assim o Flask é instalado no Python do ambiente virtual e evita erros de "comando não encontrado".

### 5. Rodar o sistema

```
python app.py
```

Abra no navegador: http://127.0.0.1:5000/login

O banco de dados (`salao.db`) é criado sozinho na primeira vez que o sistema roda, já com os serviços cadastrados.

## Como usar

1. Clique em **Cadastre-se** e crie uma conta com nome, telefone e senha.
2. Entre com o nome e a senha.
3. Na página inicial, veja os serviços, clique em **Novo agendamento** e realize seu agendamento informando data, horário e serviços.
4. Em **Meus agendamentos**, escolha um período e clique em **Filtrar**.
5. Clique em **Ver detalhes** para ver os serviços e o total, e em **Alterar** para mudar a data ou o horário.
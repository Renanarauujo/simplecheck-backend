# 📂 Backend → README.md

# ✅ SimpleCheck - Backend

Backend do projeto **SimpleCheck**, uma aplicação ToDo List com API RESTful feita em **Flask + SQLite**.

---

## 🚀 Tecnologias

* [Python 3.x](https://www.python.org/)
* [Flask](https://flask.palletsprojects.com/)
* [SQLite](https://www.sqlite.org/)
* [Flasgger (Swagger)](https://github.com/flasgger/flasgger)
* [Flask-CORS](https://flask-cors.readthedocs.io/)

---

## 📂 Estrutura do projeto

```
backend/
│ app.py              # inicialização da aplicação Flask
│ requirements.txt    # dependências Python
│ README.md           # este arquivo
│
├── routes/           # rotas da API
├── services/         # regras de negócio
├── repositories/     # acesso ao banco de dados
├── models/           # classes de domínio (Todo, etc.)
└── db/
   ├── schema.sql     # definição das tabelas
   └── init_db.py     # inicializa o banco SQLite
```

---

## ⚙️ Instalação

### 1. Clonar repositório

```bash
git clone https://github.com/seu-usuario/simplecheck-backend.git
cd simplecheck-backend
```

### 2. Criar e ativar ambiente virtual

```bash
# criar venv
python -m venv venv

# ativar no Linux/Mac
source venv/bin/activate

# ativar no Windows
venv\Scripts\activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 🗄️ Banco de Dados

Criar o banco SQLite (`todos.db`) a partir do schema:

```bash
cd backend
python db/init_db.py
```

### ▶️ Executar API

```bash
python app.py
```

A API rodará em:
👉 [http://127.0.0.1:5000](http://127.0.0.1:5000)

### 📖 Documentação Swagger

Acesse em:
👉 [http://127.0.0.1:5000/apidocs](http://127.0.0.1:5000/apidocs)

### 🔗 Rotas principais

* **POST** `/api/todos` → criar tarefa
* **GET** `/api/todos` → listar tarefas
* **PUT** `/api/todos/<id>` → atualizar tarefa
* **DELETE** `/api/todos/<id>` → excluir tarefa

---


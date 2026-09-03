# Helpdesk API

API REST para registro de chamados de suporte, em Python + Flask + SQLAlchemy (SQLite), com arquitetura em camadas (Controller → Service → Repository → Model).

## Como executar

```bash
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

O banco `helpdesk.db` é criado automaticamente na primeira execução. A API roda em `http://localhost:5000`.

## Endpoints

- GET /usuarios
- POST /usuarios
- PUT /usuarios/<id>
- DELETE /usuarios/<id>
- GET /usuarios/<id>/chamados

- GET /chamados
- POST /chamados
- PUT /chamados/<id>
- DELETE /chamados/<id>
- PATCH /chamados/<id>/iniciar
- PATCH /chamados/<id>/encerrar
- GET /chamados/abertos
- GET /chamados/prioridade/alta

- GET /estatisticas

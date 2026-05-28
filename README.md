# API Bancária Assíncrona com FastAPI

Projeto de exemplo de uma API bancária RESTful usando FastAPI, autenticação JWT e transações de depósito/saque.

## Instalação

1. Crie um ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instale as dependências:

```powershell
pip install -r requirements.txt
```

## Executar

```powershell
uvicorn app:app --reload
```

## Endpoints principais

- `POST /register` - criar conta corrente
- `POST /token` - autenticar e receber JWT
- `POST /accounts/{account_id}/transactions` - cadastrar depósito/saque
- `GET /accounts/{account_id}/statement` - exibir extrato
- `GET /accounts/me` - obter dados da conta autenticada

## Observações

- Apenas usuários autenticados podem acessar os endpoints protegidos.
- Saques são bloqueados quando o saldo é insuficiente.
- Depósitos e saques não permitem valores negativos.

# StudyManager API (FastAPI)

API RESTful para gerenciamento de **usuários**, **cursos** e **matrículas**, desenvolvida em **FastAPI + SQLAlchemy**, aplicando conceitos de **Arquitetura Limpa** e **Clean Code**.

## Como executar

1. **Criar e ativar o ambiente virtual (opcional, mas recomendado)**

```bash
python -m venv venv
venv\Scripts\activate
```

2. **Instalar dependências**

```bash
pip install -r requirements.txt
```

3. **Rodar a API**

```bash
uvicorn app.main:app --reload
```

4. **Acessar a documentação automática**

- Documentação Swagger: `http://localhost:8000/docs`
- Documentação Redoc: `http://localhost:8000/redoc`

## Estrutura de pastas (visão geral)

- `app/`
  - `api/` – controladores/rotas (camada de interface)
  - `core/` – configurações e exceções de domínio
  - `infrastructure/` – configuração do ORM e banco de dados
  - `models/` – modelos ORM (entidades persistidas)
  - `repositories/` – acesso a dados (abstração sobre o ORM)
  - `schemas/` – modelos Pydantic (DTOs de entrada/saída)
  - `services/` – regras de negócio (casos de uso)

Essa organização segue princípios de Arquitetura Limpa: as **regras de negócio** ficam concentradas em `services/`, os **detalhes de infraestrutura** (ORM, banco) em `infrastructure/` e `models/`, enquanto os **controladores** em `api/` apenas orquestram a chamada dos casos de uso e tratam o protocolo HTTP, mantendo baixa acoplamento e alta coesão entre as camadas.


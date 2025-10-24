💡 Cidades ESG Inteligentes: API de Eficiência Energética

API desenvolvida para ser o backbone de sistemas de gestão de sustentabilidade e eficiência energética, com foco em métricas ESG (Ambiental, Social e Governança).

Construída com FastAPI e PostgreSQL, a aplicação disponibiliza endpoints para o gerenciamento de projetos voltados à redução de consumo energético e impacto ambiental.
Todo o ciclo de desenvolvimento, testes e implantação é automatizado com CI/CD via GitHub Actions.

🧰 Tecnologias Utilizadas

⚡ FastAPI → Framework moderno e rápido para construção da API

🐘 PostgreSQL → Banco de dados relacional robusto e escalável

🧭 SQLAlchemy → ORM para interação com o banco de dados

🐳 Docker & Docker Compose → Contêineres para ambientes consistentes

🤖 GitHub Actions → Pipeline automatizado de build, teste e deploy

🧪 Como Executar Localmente com Docker Compose
📋 Pré-requisitos

Docker
 instalado

Docker Compose
 instalado

📝 1. Crie o arquivo .env

Na raiz do projeto, crie um arquivo chamado .env com o seguinte conteúdo:

# Configuração do PostgreSQL
POSTGRES_USER=carol
POSTGRES_PASSWORD=12345
POSTGRES_DB=esg_db

# Conexão da API com o banco
POSTGRES_HOST=db
POSTGRES_PORT=5432
DATABASE_URL=postgresql+psycopg2://${POSTGRES_USER}:${POSTGRES_PASSWORD}@${POSTGRES_HOST}:${POSTGRES_PORT}/${POSTGRES_DB}

🐳 2. Suba os containers com Docker Compose
docker compose up --build

🌐 3. Acesse a aplicação

📜 Swagger UI: http://localhost:8000/docs

🏠 Endpoint raiz: http://localhost:8000/

📂 Estrutura de Pastas
MEU_PROJETO_ESG/
├── .github/workflows/ci-cd.yml     # Pipeline de automação CI/CD
├── app/
│   ├── main.py                     # Instância principal do FastAPI
│   ├── database.py                 # Configuração do SQLAlchemy
│   ├── models.py                   # Definições das tabelas
│   ├── schemas.py                  # Modelos Pydantic (Input/Output)
│   ├── crud.py                     # Lógica de acesso ao banco
│   └── __init__.py
├── tests/
├── docker-compose.yml
├── Dockerfile
└── requirements.txt

🌐 Endpoints Principais

GET / → ✅ Verifica se a API está online

GET /projetos → 📊 Lista todos os projetos cadastrados

POST /projetos → ✍️ Cria um novo projeto no banco de dados

🚀 Pipeline CI/CD — GitHub Actions

Este projeto utiliza GitHub Actions para garantir integração e entrega contínuas, automatizando desde o build até o deploy.

🧪 Etapa 1 — Build & Testes

🚨 Acionado em push ou pull request na branch main

⚙️ Configura Python 3.11

📦 Instala as dependências

🧪 Executa testes automatizados com pytest

🐳 Etapa 2 — Build & Push da Imagem

🔐 Login no Docker Hub via GitHub Secrets

🏗️ Build da imagem Docker da API

☁️ Push para o repositório Docker Hub:

caroles07781/esg-rumo:latest

☁️ Etapa 3 — Deploy Staging & Produção

🐳 Usa docker compose para subir ambientes

🚀 Deploy automático a cada push bem-sucedido na branch main

🌍 Permite gerenciar staging e produção de forma padronizada

🔐 GitHub Secrets Necessários

Vá em Settings → Secrets → Actions no seu repositório e adicione:

Nome	             Descrição
DOCKERHUB_USERNAME	 Seu nome de usuário no Docker Hub
DOCKERHUB_TOKEN	     Seu token de acesso (PAT) gerado no Docker Hub
🧭 Comandos Úteis

📦 Build e subir containers

docker compose up --build


🧹 Parar containers

docker compose down


🧼 Remover containers e volumes

docker compose down -v


🔁 Rebuild e restart

docker compose up -d --build

✨ Contribuindo

1. Faça um fork do repositório


2. Crie uma nova branch com sua feature:

git checkout -b minha-feature


3. Faça commits com mensagens claras:

git commit -m "Adiciona nova feature X"


4. Envie para o seu fork:

git push origin minha-feature


5. Abra um Pull Request 🚀

📜 Licença

Este projeto é distribuído sob a licença MIT.
Sinta-se livre para usar, modificar e contribuir.# ESG---Eficiencia-Energetica

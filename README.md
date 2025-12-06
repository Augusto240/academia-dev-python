# Academia Dev Python

Sistema de gerenciamento de alunos, cursos e matriculas desenvolvido com Django e Django Rest Framework.

## Tecnologias Utilizadas

- Python 3.11
- Django 4.2
- Django Rest Framework 3.14
- PostgreSQL 15
- Docker e Docker Compose

## Como Executar o Projeto

### Pre-requisitos

- Docker instalado
- Docker Compose instalado

### Passo a passo

1.  Clone o repositorio:
```bash
git clone https://github. com/seu-usuario/academia-dev-python.git
cd academia-dev-python
```

2.  Execute com Docker Compose:
```bash
docker-compose up --build
```

3. Aguarde a inicializacao e acesse:
- Frontend: http://localhost:8000
- Admin: http://localhost:8000/admin
- API: http://localhost:8000/api

### Criar um superusuario (opcional)

Para acessar o Django Admin, crie um superusuario:

```bash
docker-compose exec web python manage.py createsuperuser
```

## Funcionalidades

### Frontend (Templates HTML)

- Dashboard geral com estatisticas
- Listagem de alunos, cursos e matriculas
- Historico individual do aluno
- Relatorio financeiro

### API REST

#### Alunos
- GET /api/alunos/ - Listar todos
- POST /api/alunos/ - Criar novo
- GET /api/alunos/{id}/ - Detalhe
- PUT /api/alunos/{id}/ - Atualizar
- DELETE /api/alunos/{id}/ - Remover

#### Cursos
- GET /api/cursos/ - Listar todos
- POST /api/cursos/ - Criar novo
- GET /api/cursos/{id}/ - Detalhe
- PUT /api/cursos/{id}/ - Atualizar
- DELETE /api/cursos/{id}/ - Remover

#### Matriculas
- GET /api/matriculas/ - Listar todas
- POST /api/matriculas/ - Criar nova
- GET /api/matriculas/{id}/ - Detalhe
- GET /api/matriculas/aluno/{aluno_id}/ - Matriculas de um aluno
- POST /api/matriculas/{id}/marcar_pago/ - Marcar como paga

#### Relatorios
- GET /api/relatorio/matriculas-por-curso/ - Total de matriculas por curso
- GET /api/relatorio/financeiro-alunos/ - Financeiro por aluno

## Estrutura do Projeto

```
academia_dev/
├── academia_dev/          # Configuracoes do projeto
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── core/                  # App principal
│   ├── models.py          # Modelos (Aluno, Curso, Matricula)
│   ├── views.py           # Views API e HTML
│   ├── serializers.py     # Serializers DRF
│   ├── admin.py           # Configuracao Admin
│   └── urls.py            # URLs do app
├── templates/             # Templates HTML
│   ├── base.html
│   ├── dashboard. html
│   ├── historico_aluno.html
│   └── financeiro.html
├── meu_database.sql       # SQL de criacao do banco
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

Desenvolvido para o processo seletivo de Estagio Python 2026.1 na TecnoTechS
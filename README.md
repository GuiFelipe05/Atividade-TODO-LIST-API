# Task Manager API

API RESTful para gerenciamento de tarefas desenvolvida com Django REST Framework.

## Como rodar o projeto

### Pré-requisitos
- Python 3.8+
- Pip

### Passos

```bash
# 1. Acesse a pasta do projeto
cd task_manager_api

# 2. Ative o ambiente virtual
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Execute as migrações
python manage.py migrate

# 5. Crie um superusuário (opcional)
python manage.py createsuperuser

# 6. Inicie o servidor
python manage.py runserver
A API estará disponível em: http://127.0.0.1:8000/api/tasks/

Endpoints disponíveis
Método	Endpoint	Descrição
GET	/api/tasks/	Lista todas as tarefas
GET	/api/tasks/{id}/	Detalha uma tarefa
GET	/api/tasks/atrasadas/	Lista tarefas atrasadas (>7 dias e não concluídas)
POST	/api/tasks/	Cria uma nova tarefa
PUT	/api/tasks/{id}/	Atualiza uma tarefa por completo
PATCH	/api/tasks/{id}/	Atualiza parcialmente uma tarefa
DELETE	/api/tasks/{id}/	Remove uma tarefa
Exemplos de payload JSON
Criar tarefa (POST)
json
{
  "title": "Estudar Django",
  "description": "Revisar DRF",
  "priority": "HIGH",
  "is_done": false,
  "category": 1
}
Atualizar tarefa (PUT/PATCH)
json
{
  "title": "Estudar Django REST",
  "is_done": true
}
Códigos de status retornados
Código	Significado
200 OK	Requisição bem-sucedida (GET, PUT, PATCH)
201 Created	Tarefa criada com sucesso (POST)
204 No Content	Tarefa removida com sucesso (DELETE)
400 Bad Request	Dados inválidos ou validação falhou
404 Not Found	Recurso não encontrado
Regras de negócio
Prioridade Alta: Não é permitido criar uma tarefa com prioridade HIGH se já existirem 3 tarefas com prioridade alta não concluídas.

Tarefas atrasadas: Endpoint /api/tasks/atrasadas/ retorna tarefas com is_done=False e created_at há mais de 7 dias.

Testes da API
1. GET /api/tasks/ - Listar todas as tarefas
https://01listadetarefas.png

2. GET /api/tasks/formulario/ - Formuario Preenchido
https://02formulariopreenchido.png

3. GET /api/tasks/resultados/ - Resultados
https://03resultados.png

4. GET /api/tasks/tarefasatrasadas/ - Tarefas Atrasadas
https://04tarefasatrasadas.png

5. Validação de prioridade - Erro ao criar tarefa com prioridade HIGH (excedeu 3 tarefas não concluídas)
https://05validaçãodeprioridade.png

Tecnologias utilizadas
Django 6.0

Django REST Framework

SQLite (banco de dados)

Desenvolvedor
Guilherme Felipe
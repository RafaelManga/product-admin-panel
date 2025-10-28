# Product Admin Panel

Sistema de gerenciamento de produtos desenvolvido com Flask, apresentando autenticação de usuário e painel administrativo completo.

## 📋 Descrição do Projeto

O **Product Admin Panel** é um sistema web modular e seguro para gerenciamento de produtos. Desenvolvido com Flask, o sistema oferece autenticação de usuários, controle de acesso administrativo e operações CRUD completas para produtos. O projeto possui uma interface moderna em HTML e CSS, banco de dados SQLite e criptografia de senhas com bcrypt.

### Funcionalidades Principais

✅ **Autenticação de Usuários**
- Sistema de login e logout seguro
- Senhas criptografadas com bcrypt
- Gerenciamento de sessões

✅ **Controle de Acesso Administrativo**
- Acesso restrito ao painel de administração
- Proteção de rotas sensíveis

✅ **Gerenciamento de Produtos (CRUD)**
- Adicionar novos produtos com nome, descrição, preço e categoria
- Editar produtos existentes
- Excluir produtos
- Listar todos os produtos com busca e filtros
- Visualizar estatísticas no dashboard

✅ **Interface Web Completa**
- Design moderno e responsivo
- Páginas HTML personalizadas para login, dashboard, lista de produtos e formulários
- Estilização CSS profissional
- Validação de formulários com JavaScript

## 🚀 Como Instalar as Dependências

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Instalação

1. Clone o repositório ou baixe os arquivos do projeto

2. Navegue até o diretório do projeto:
```bash
cd product-admin-panel
```

3. (Opcional) Crie e ative um ambiente virtual:
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

4. Instale as dependências:
```bash
pip install -r requirements.txt
```

## 💻 Como Executar o Sistema Localmente

### Inicialização do Banco de Dados

O banco de dados SQLite será criado automaticamente na primeira execução. Para inicializar manualmente:

```bash
python -m app.database
```

### Executar a Aplicação

No diretório raiz do projeto, execute:

```bash
python run.py
```

Ou como módulo:

```bash
python -m app.main
```

O servidor será iniciado em: **http://localhost:5000**

Você verá a seguinte mensagem no terminal:
```
==================================================
Flask Product Admin Panel
==================================================
Server running at: http://localhost:5000
Default admin login: admin / admin123
==================================================
```

### Acessar a Aplicação

1. Abra seu navegador
2. Acesse: `http://localhost:5000`
3. Faça login com as credenciais padrão:
   - **Usuário:** admin
   - **Senha:** admin123

⚠️ **Importante:** Altere a senha padrão após o primeiro login para garantir a segurança!

## 🔐 Como Acessar o Painel Administrativo

1. **Login:** Acesse a página de login em `http://localhost:5000/login`

2. **Credenciais Padrão:**
   - Usuário: `admin`
   - Senha: `admin123`

3. **Dashboard:** Após o login, você será redirecionado para o dashboard com estatísticas gerais

4. **Gerenciar Produtos:** Clique em "Products" na barra de navegação para:
   - Ver lista completa de produtos
   - Adicionar novos produtos
   - Editar produtos existentes
   - Excluir produtos
   - Buscar produtos por nome ou categoria

5. **Logout:** Clique em "Logout" no canto superior direito para encerrar a sessão

## 📁 Estrutura do Projeto

```
product-admin-panel/
├── app/
│   ├── main.py              # Ponto de entrada da aplicação Flask
│   ├── models.py            # Modelos de dados (User e Product)
│   ├── routes.py            # Rotas e controladores de requisições
│   ├── controller.py        # Lógica de negócio e operações no banco
│   ├── database.py          # Conexão e inicialização do SQLite
│   ├── utils.py             # Funções auxiliares e validadores
│   ├── templates/
│   │   ├── login.html       # Página de login
│   │   ├── dashboard.html   # Painel administrativo
│   │   ├── products.html    # Lista de produtos
│   │   └── form.html        # Formulário de adicionar/editar produto
│   └── static/
│       └── style.css        # Estilos CSS personalizados
├── requirements.txt         # Dependências do projeto
├── README.md                # Este arquivo
└── database.db              # Banco de dados SQLite (criado automaticamente)
```

### Descrição dos Módulos

**app/main.py**
- Inicializa a aplicação Flask
- Configura chave secreta para sessões
- Cria usuário admin padrão
- Define ponto de entrada da aplicação

**app/models.py**
- Define classes `User` e `Product`
- Métodos para conversão de dados
- Representação de objetos do banco de dados

**app/routes.py**
- Define todas as rotas da aplicação
- Controladores de requisições HTTP
- Integração com templates HTML
- Validação de formulários

**app/controller.py**
- `UserController`: Operações de usuários (criar, autenticar, buscar)
- `ProductController`: Operações CRUD de produtos
- Lógica de negócio separada das rotas

**app/database.py**
- Gerenciamento de conexão com SQLite
- Criação de tabelas (users e products)
- Inicialização do banco de dados

**app/utils.py**
- Funções de hash de senha (bcrypt)
- Decoradores de autenticação (`@login_required`, `@admin_required`)
- Validadores de dados (username, password, product data)

**app/templates/**
- Templates HTML com Jinja2
- Design responsivo e acessível
- Integração com CSS e JavaScript

**app/static/style.css**
- Design system com variáveis CSS
- Layout responsivo (mobile-first)
- Componentes reutilizáveis
- Tema moderno e profissional

## 🛡️ Segurança

- **Senhas criptografadas:** Utiliza bcrypt para hash de senhas
- **Sessões seguras:** Flask sessions com chave secreta
- **Validação de entrada:** Validação de dados no backend
- **Proteção de rotas:** Decoradores para controle de acesso
- **SQL Injection:** Uso de queries parametrizadas

## 🎨 Tecnologias Utilizadas

- **Backend:** Python 3, Flask 3.0
- **Banco de Dados:** SQLite
- **Autenticação:** Flask Sessions, bcrypt
- **Frontend:** HTML5, CSS3, JavaScript
- **Template Engine:** Jinja2

## 📝 Licença

Este projeto é de código aberto e está disponível para uso educacional e comercial.

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para:
- Reportar bugs
- Sugerir novas funcionalidades
- Enviar pull requests

## 📧 Contato

Para dúvidas ou sugestões sobre o projeto, entre em contato através do GitHub.

---

**Desenvolvido com ❤️ usando Flask**


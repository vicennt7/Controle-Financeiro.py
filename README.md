# Controle Financeiro Pessoal

Um aplicativo web completo para controle financeiro pessoal desenvolvido com Django.

## Funcionalidades

- **Dashboard**: Visão geral das finanças com gráficos e estatísticas
- **Transações**: Gerenciamento completo de receitas e despesas
- **Categorias**: Organização de transações por categorias personalizáveis
- **Contas**: Controle de múltiplas contas bancárias e cartões
- **Relatórios**: Análise detalhada de gastos e receitas por período
- **Metas Financeiras**: Definição e acompanhamento de objetivos financeiros
- **Autenticação**: Sistema de login e registro de usuários

## Tecnologias Utilizadas

- **Backend**: Django 4.2.25
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Gráficos**: Chart.js
- **Ícones**: Font Awesome
- **Banco de Dados**: SQLite (desenvolvimento)

## Instalação

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passos para Instalação

1. **Clone o repositório ou baixe os arquivos**

2. **Navegue até o diretório do projeto**
   ```bash
   cd TRABALHO-DJANGO
   ```

3. **Crie um ambiente virtual**
   ```bash
   python3 -m venv venv
   ```

4. **Ative o ambiente virtual**
   
   **No Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   **No macOS/Linux:**
   ```bash
   source venv/bin/activate
   ```

5. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```

6. **Execute as migrações do banco de dados**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

7. **Crie um superusuário (opcional)**
   ```bash
   python manage.py createsuperuser
   ```

8. **Execute o servidor de desenvolvimento**
   ```bash
   python manage.py runserver
   ```

9. **Acesse o aplicativo**
   
   Abra seu navegador e acesse: `http://127.0.0.1:8000`

## Como Usar

### 1. Primeiro Acesso

- Acesse a página inicial
- Clique em "Criar Conta" para registrar-se
- Preencha os dados solicitados
- Faça login com suas credenciais

### 2. Configuração Inicial

**Criar Categorias:**
- Acesse "Categorias" no menu
- Clique em "Nova Categoria"
- Defina categorias para receitas e despesas
- Personalize cores e ícones

**Adicionar Contas:**
- Acesse "Contas" no menu
- Clique em "Nova Conta"
- Adicione suas contas bancárias e cartões
- Defina o saldo inicial de cada conta

### 3. Gerenciamento de Transações

**Adicionar Transações:**
- Acesse "Transações" no menu
- Clique em "Nova Transação"
- Preencha os dados da transação
- Selecione a categoria e conta
- Salve a transação

**Visualizar Transações:**
- Use os filtros para encontrar transações específicas
- Edite ou exclua transações conforme necessário

### 4. Relatórios

- Acesse "Relatórios" no menu
- Selecione o período desejado
- Escolha categorias ou contas específicas
- Visualize gráficos e estatísticas detalhadas

### 5. Metas Financeiras

- Acesse "Metas" no menu
- Clique em "Nova Meta"
- Defina o valor e prazo da meta
- Acompanhe o progresso no dashboard

## Estrutura do Projeto

```
TRABALHO-DJANGO/
├── financas/                    # App principal
│   ├── models.py               # Modelos de dados
│   ├── views.py                # Views (lógica de negócio)
│   ├── forms.py                # Formulários
│   ├── urls.py                 # URLs do app
│   ├── admin.py                # Configuração do admin
│   └── templates/              # Templates HTML
│       └── financas/
├── financeiro_pessoal/         # Configurações do projeto
│   ├── settings.py             # Configurações
│   └── urls.py                 # URLs principais
├── static/                     # Arquivos estáticos
│   └── css/
├── manage.py                   # Script de gerenciamento
├── requirements.txt            # Dependências
└── README.md                   # Este arquivo
```

## Funcionalidades Detalhadas

### Dashboard
- Resumo financeiro geral
- Saldo total de todas as contas
- Receitas e despesas do mês atual
- Transações recentes
- Metas ativas com progresso
- Gráfico de despesas por categoria

### Transações
- CRUD completo (Criar, Ler, Atualizar, Deletar)
- Filtros por tipo, categoria e conta
- Paginação para grandes volumes
- Status de transação (pendente, realizada, cancelada)
- Suporte a transferências entre contas

### Categorias
- Categorias personalizáveis
- Cores e ícones personalizados
- Separação entre receitas e despesas
- Sugestões de categorias comuns

### Contas
- Múltiplos tipos de conta
- Controle de saldo automático
- Status ativo/inativo
- Histórico de movimentações

### Relatórios
- Filtros por período personalizáveis
- Gráficos de pizza para categorias
- Tabelas detalhadas de transações
- Resumo financeiro do período

### Metas Financeiras
- Metas com prazos definidos
- Acompanhamento de progresso
- Categorias relacionadas
- Status ativo/inativo

## Personalização

### Cores e Estilos
- Edite o arquivo `static/css/style.css`
- Modifique as variáveis CSS no início do arquivo
- Personalize cores, fontes e espaçamentos

### Funcionalidades
- Adicione novos campos nos modelos em `models.py`
- Crie novas views em `views.py`
- Adicione templates em `templates/financas/`

## Solução de Problemas

### Erro de Migração
```bash
python manage.py makemigrations financas
python manage.py migrate
```

### Erro de Estáticos
```bash
python manage.py collectstatic
```

### Reset do Banco de Dados
```bash
rm db.sqlite3
python manage.py migrate
```

## Contribuição

Para contribuir com o projeto:

1. Faça um fork do repositório
2. Crie uma branch para sua feature
3. Faça suas alterações
4. Teste as funcionalidades
5. Envie um pull request

## Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

## Suporte

Para suporte ou dúvidas, entre em contato através dos issues do repositório.

---

**Desenvolvido com ❤️ usando Django**

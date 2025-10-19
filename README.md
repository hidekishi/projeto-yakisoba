# Sistema de Gerenciamento de Vendas de Yakisoba

Sistema web desenvolvido em Django para gerenciar vendas de yakisoba em promoções. Permite consultar, atualizar e importar dados de vendas a partir de planilhas Excel.

## 📋 Funcionalidades

- ✅ Consulta de vendas por número de ficha, nome do comprador e nome do vendedor
- ✅ Filtro por status (retirado/pendente)
- ✅ Marcação e desmarcação de status "retirado"
- ✅ Adição e edição de observações
- ✅ Importação de dados de planilhas Excel (.xlsx) - suporta múltiplas abas/sheets
- ✅ Exportação de dados para Excel preservando formatação
- ✅ Registro rápido de retiradas por número de ficha
- ✅ Interface administrativa Django completa
- ✅ Interface web responsiva com Bootstrap

## 🚀 Instalação e Configuração

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passos para Instalação

1. **Clone ou baixe este projeto**

2. **Crie e ative um ambiente virtual (já criado)**
   O ambiente virtual já está configurado em `.venv`

3. **As dependências já foram instaladas:**
   - Django 5.2.7
   - openpyxl (para leitura de arquivos Excel)
   - Pillow (para suporte a imagens no Django)

4. **As migrações já foram aplicadas**
   O banco de dados SQLite já está configurado.

5. **Crie um superusuário para acessar o admin:**
   ```powershell
   C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py createsuperuser
   ```

6. **Inicie o servidor de desenvolvimento:**
   ```powershell
   C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py runserver
   ```

7. **Acesse a aplicação:**
   - Interface principal: http://localhost:8000/
   - Painel administrativo: http://localhost:8000/admin/

## 📊 Formato da Planilha Excel

Para importar dados, sua planilha Excel (.xlsx) deve ter as seguintes colunas (nesta ordem):

| Coluna | Nome | Tipo | Obrigatório |
|--------|------|------|-------------|
| A | Número da Ficha | Número | Sim |
| B | Nome do Comprador | Texto | Não |
| C | Nome do Vendedor | Texto | Não |
| D | Status | Texto | Não |
| E | Observação | Texto | Não |

**Exemplo:**

| Número da Ficha | Nome do Comprador | Nome do Vendedor | Status | Observação |
|-----------------|-------------------|------------------|--------|------------|
| 1 | João Silva | Maria Santos | retirado | Pagamento à vista |
| 2 | Ana Costa | Maria Santos | | Aguardando retirada |
| 3 | Pedro Souza | Carlos Lima | retirado | |

**Notas:**
- A primeira linha (cabeçalho) será ignorada
- O número da ficha deve ser único
- Para marcar como retirado, use "retirado" no campo Status
- Campos vazios são permitidos, exceto o número da ficha

## 🎯 Como Usar

### 1. Importar Dados do Excel

1. Clique em "Importar" no menu
2. Selecione seu arquivo .xlsx (pode conter múltiplas abas/sheets)
3. Marque "Sobrescrever dados existentes" se quiser atualizar registros existentes
4. Clique em "Importar Dados"

**Nota:** O sistema irá processar todas as abas do arquivo Excel automaticamente.

### 2. Exportar Dados para Excel

1. Clique em "Exportar" no menu ou no botão "Exportar Excel" na página inicial
2. O arquivo será baixado automaticamente com formatação preservada
3. O arquivo contém todas as vendas ordenadas por número de ficha

### 3. Registro Rápido de Retiradas

Para marcar retiradas de forma rápida e sucessiva:
1. Clique em "Registro Rápido" no menu
2. Digite o número da ficha
3. Pressione Enter ou clique em "Marcar como RETIRADO"
4. O campo é limpo automaticamente para o próximo registro
5. Ideal para uso no momento da entrega

### 4. Consultar Vendas

Na página inicial, você pode:
- Buscar por número de ficha específico
- Buscar por nome do comprador (busca parcial)
- Buscar por nome do vendedor (busca parcial)
- Filtrar por status (Todos/Retirado/Pendente)

### 5. Editar uma Venda

1. Clique no ícone de lápis (editar) na linha da venda
2. Altere os campos necessários
3. Clique em "Salvar Alterações"

### 6. Marcar/Desmarcar como Retirado

- Clique no botão verde (✓) para marcar como retirado
- Clique no botão cinza (✗) para desmarcar

### 7. Ver Detalhes

Clique no ícone de olho para ver informações completas da venda, incluindo datas de cadastro e atualização.

## 🔧 Estrutura do Projeto

```
projeto-yakisoba/
├── yakisoba_project/        # Configurações do projeto Django
│   ├── settings.py          # Configurações principais
│   └── urls.py              # URLs principais
├── vendas/                  # Aplicação de vendas
│   ├── models.py            # Modelo Venda
│   ├── views.py             # Views (lógica)
│   ├── forms.py             # Formulários
│   ├── admin.py             # Configuração do admin
│   ├── urls.py              # URLs da aplicação
│   └── templates/vendas/    # Templates HTML
│       ├── base.html        # Template base
│       ├── index.html       # Página inicial/consulta
│       ├── editar.html      # Página de edição
│       ├── detalhes.html    # Página de detalhes
│       └── importar.html    # Página de importação
├── manage.py                # Script de gerenciamento Django
├── db.sqlite3              # Banco de dados SQLite
└── README.md               # Este arquivo
```

## 📱 Interface Administrativa

O Django Admin oferece funcionalidades adicionais:

1. Acesse http://localhost:8000/admin/
2. Faça login com o superusuário criado
3. Você pode:
   - Visualizar todas as vendas em uma tabela
   - Editar status diretamente na lista
   - Usar filtros avançados
   - Buscar por qualquer campo
   - Selecionar múltiplas vendas e marcar/desmarcar em lote

## 🛠️ Tecnologias Utilizadas

- **Backend:** Django 5.2.7
- **Frontend:** Bootstrap 5.3, Bootstrap Icons
- **Banco de Dados:** SQLite (desenvolvimento)
- **Excel:** openpyxl

## 📝 Comandos Úteis

```powershell
# Criar novo superusuário
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py createsuperuser

# Iniciar servidor de desenvolvimento
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py runserver

# Criar novas migrações (após alterar models.py)
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py makemigrations

# Aplicar migrações
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py migrate

# Abrir shell interativo do Django
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py shell
```

## 🎨 Personalização

Você pode personalizar a aparência editando os templates em `vendas/templates/vendas/`. As cores e estilos estão no arquivo `base.html`.

## 📞 Suporte

Para dúvidas ou problemas, verifique:
1. Se todas as dependências estão instaladas
2. Se as migrações foram aplicadas
3. Se o servidor está rodando corretamente

## 📄 Licença

Este projeto foi desenvolvido para uso interno.

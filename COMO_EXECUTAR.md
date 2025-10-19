# 🚀 Como Executar o Projeto

## Primeira Vez (Configuração Inicial)

### 1. Criar um Superusuário (Administrador)

Abra um novo terminal PowerShell e execute:

```powershell
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py createsuperuser
```

Preencha as informações solicitadas:
- **Username:** Escolha um nome de usuário (ex: admin)
- **Email:** Pode deixar em branco (pressione Enter)
- **Password:** Digite uma senha (não aparece enquanto digita)
- **Password (again):** Digite a senha novamente

### 2. Aplicar Migrações do Banco de Dados

```powershell
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py migrate
```

---

## Iniciando o Servidor

### Opção 1: Comando Completo

```powershell
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py runserver
```

### Opção 2: Ativar ambiente virtual primeiro

```powershell
# 1. Ativar o ambiente virtual
.venv\Scripts\Activate.ps1

# 2. Iniciar servidor
python manage.py runserver
```

---

## Acessando o Sistema

Após iniciar o servidor, você verá uma mensagem como:
```
Starting development server at http://127.0.0.1:8000/
```

Abra seu navegador e acesse:

### 🌐 URLs Principais:

- **Interface Principal (Consulta):**  
  http://localhost:8000/

- **Registro Rápido (Retiradas):**  
  http://localhost:8000/registro-rapido/

- **Importar Excel:**  
  http://localhost:8000/importar/

- **Exportar Excel:**  
  http://localhost:8000/exportar/

- **Painel Admin:**  
  http://localhost:8000/admin/  
  (Use o usuário e senha criados no passo 1)

---

## Importando Dados de Exemplo

### Criar arquivo de exemplo (se ainda não existe):

```powershell
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe criar_exemplo_excel.py
```

Ou para exemplo com múltiplas abas:

```powershell
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe criar_exemplo_multiplas_abas.py
```

### Importar:

1. Acesse http://localhost:8000/importar/
2. Selecione o arquivo `exemplo_vendas.xlsx` ou `exemplo_multiplas_abas.xlsx`
3. Clique em "Importar Dados"

---

## Parando o Servidor

No terminal onde o servidor está rodando, pressione:

```
CTRL + C
```

Ou simplesmente feche o terminal.

---

## Resumo Rápido

```powershell
# Primeira vez:
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py createsuperuser
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py migrate

# Toda vez que for usar:
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py runserver

# Abra no navegador:
http://localhost:8000/
```

---

## Problemas Comuns

### "No module named django"
**Solução:** Certifique-se de estar usando o Python do ambiente virtual:
```powershell
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py runserver
```

### "That port is already in use"
**Solução:** Use outra porta:
```powershell
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py runserver 8080
```
E acesse: http://localhost:8080/

### Erro de permissão no PowerShell
**Solução:** Execute o PowerShell como Administrador ou use:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

---

## 🎯 Pronto!

O servidor está rodando e você pode usar o sistema em:
**http://localhost:8000/**

Comece pelo **Registro Rápido** para uma experiência otimizada! ⚡

# 🚀 Início Rápido - Sistema Yakisoba

## Para começar a usar AGORA:

### 1️⃣ Criar um administrador (faça isso primeiro!)

Abra um novo terminal e execute:
```powershell
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py createsuperuser
```

Preencha:
- Username (nome de usuário)
- Email (pode deixar em branco)
- Password (senha - não aparece enquanto digita)

### 2️⃣ Acessar o sistema

O servidor já está rodando! Abra no navegador:

- **Interface Principal:** http://localhost:8000/
- **Painel Admin:** http://localhost:8000/admin/
- **Registro Rápido:** http://localhost:8000/registro-rapido/

### 3️⃣ Testar a importação

1. Acesse http://localhost:8000/importar/
2. Selecione o arquivo `exemplo_vendas.xlsx` (já foi criado na pasta do projeto)
3. Clique em "Importar Dados"
4. Pronto! 10 vendas de exemplo foram importadas

### 4️⃣ Funcionalidades disponíveis

Na interface principal (http://localhost:8000/):
- ✅ Buscar por número da ficha
- ✅ Buscar por nome do comprador
- ✅ Buscar por nome do vendedor
- ✅ Filtrar por status (Retirado/Pendente)
- ✅ Marcar/desmarcar como retirado
- ✅ Editar vendas
- ✅ Ver detalhes completos
- ✅ Exportar para Excel
- ✅ Importar de Excel (múltiplas abas suportadas)

**Registro Rápido (http://localhost:8000/registro-rapido/):**
- ✅ Marcar retiradas digitando apenas o número da ficha
- ✅ Interface otimizada para uso rápido e sucessivo
- ✅ Ideal para usar no momento da entrega

### 5️⃣ Parar o servidor

Quando terminar, pressione `CTRL+C` no terminal onde o servidor está rodando.

### 6️⃣ Iniciar novamente depois

```powershell
C:/Users/user/Projetos/projeto-yakisoba/.venv/Scripts/python.exe manage.py runserver
```

---

## 📊 Sua planilha Excel deve ter estas colunas:

| A | B | C | D | E |
|---|---|---|---|---|
| Número da Ficha | Nome do Comprador | Nome do Vendedor | Status | Observação |
| 1 | João Silva | Maria Santos | retirado | Pagamento à vista |
| 2 | Ana Costa | Maria Santos | | Aguardando |

**Importante:** A primeira linha (cabeçalho) é ignorada!

---

## 🎯 Dicas

- O arquivo `exemplo_vendas.xlsx` tem 10 vendas de exemplo prontas para importar
- Você pode editar este arquivo ou criar o seu próprio seguindo o mesmo formato
- No painel Admin você tem controle total e pode fazer edições em lote

**Pronto para usar! 🎉**

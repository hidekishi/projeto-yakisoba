"""
Script para criar um arquivo Excel de exemplo para importação no sistema.
Execute este script para gerar um arquivo exemplo_vendas.xlsx
"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

# Criar um novo workbook
wb = Workbook()
ws = wb.active
ws.title = "Vendas Yakisoba"

# Definir cabeçalhos
headers = ["Número da Ficha", "Nome do Comprador", "Nome do Vendedor", "Status", "Observação"]
ws.append(headers)

# Estilizar cabeçalhos
header_font = Font(bold=True, color="FFFFFF")
header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")

for cell in ws[1]:
    cell.font = header_font
    cell.fill = header_fill

# Adicionar dados de exemplo
dados_exemplo = [
    [1, "João Silva", "Maria Santos", "retirado", "Pagamento à vista"],
    [2, "Ana Costa", "Maria Santos", "", "Aguardando retirada"],
    [3, "Pedro Souza", "Carlos Lima", "retirado", ""],
    [4, "Mariana Oliveira", "Carlos Lima", "", "Pedido especial sem cebola"],
    [5, "Roberto Alves", "Maria Santos", "", ""],
    [6, "Fernanda Lima", "José Pereira", "retirado", "Entrega programada"],
    [7, "Carlos Eduardo", "José Pereira", "", ""],
    [8, "Juliana Martins", "Maria Santos", "retirado", "Pagamento no cartão"],
    [9, "Ricardo Barbosa", "Carlos Lima", "", "Cliente frequente"],
    [10, "Patrícia Rocha", "José Pereira", "", ""],
]

for linha in dados_exemplo:
    ws.append(linha)

# Ajustar largura das colunas
ws.column_dimensions['A'].width = 18
ws.column_dimensions['B'].width = 25
ws.column_dimensions['C'].width = 25
ws.column_dimensions['D'].width = 15
ws.column_dimensions['E'].width = 35

# Salvar o arquivo
nome_arquivo = "exemplo_vendas.xlsx"
wb.save(nome_arquivo)
print(f"Arquivo '{nome_arquivo}' criado com sucesso!")
print(f"Você pode usar este arquivo para testar a importação no sistema.")

"""
Script para criar um arquivo Excel de exemplo com múltiplas abas
"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

# Criar um novo workbook
wb = Workbook()

# Remover a planilha padrão
wb.remove(wb.active)

# Definir cabeçalhos
headers = ["Número da Ficha", "Nome do Comprador", "Nome do Vendedor", "Status", "Observação"]

header_font = Font(bold=True, color="FFFFFF")
header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")

# ABA 1: Vendedor Maria Santos
ws1 = wb.create_sheet("Maria Santos")
ws1.append(headers)

# Estilizar cabeçalhos
for cell in ws1[1]:
    cell.font = header_font
    cell.fill = header_fill

dados_maria = [
    [1, "João Silva", "Maria Santos", "retirado", "Pagamento à vista"],
    [2, "Ana Costa", "Maria Santos", "", "Aguardando retirada"],
    [5, "Roberto Alves", "Maria Santos", "", ""],
    [8, "Juliana Martins", "Maria Santos", "retirado", "Pagamento no cartão"],
]

for linha in dados_maria:
    ws1.append(linha)

# Ajustar largura das colunas
ws1.column_dimensions['A'].width = 18
ws1.column_dimensions['B'].width = 25
ws1.column_dimensions['C'].width = 25
ws1.column_dimensions['D'].width = 15
ws1.column_dimensions['E'].width = 35

# ABA 2: Vendedor Carlos Lima
ws2 = wb.create_sheet("Carlos Lima")
ws2.append(headers)

# Estilizar cabeçalhos
for cell in ws2[1]:
    cell.font = header_font
    cell.fill = header_fill

dados_carlos = [
    [3, "Pedro Souza", "Carlos Lima", "retirado", ""],
    [4, "Mariana Oliveira", "Carlos Lima", "", "Pedido especial sem cebola"],
    [9, "Ricardo Barbosa", "Carlos Lima", "", "Cliente frequente"],
]

for linha in dados_carlos:
    ws2.append(linha)

ws2.column_dimensions['A'].width = 18
ws2.column_dimensions['B'].width = 25
ws2.column_dimensions['C'].width = 25
ws2.column_dimensions['D'].width = 15
ws2.column_dimensions['E'].width = 35

# ABA 3: Vendedor José Pereira
ws3 = wb.create_sheet("José Pereira")
ws3.append(headers)

# Estilizar cabeçalhos
for cell in ws3[1]:
    cell.font = header_font
    cell.fill = header_fill

dados_jose = [
    [6, "Fernanda Lima", "José Pereira", "retirado", "Entrega programada"],
    [7, "Carlos Eduardo", "José Pereira", "", ""],
    [10, "Patrícia Rocha", "José Pereira", "", ""],
]

for linha in dados_jose:
    ws3.append(linha)

ws3.column_dimensions['A'].width = 18
ws3.column_dimensions['B'].width = 25
ws3.column_dimensions['C'].width = 25
ws3.column_dimensions['D'].width = 15
ws3.column_dimensions['E'].width = 35

# Salvar o arquivo
nome_arquivo = "exemplo_multiplas_abas.xlsx"
wb.save(nome_arquivo)
print(f"Arquivo '{nome_arquivo}' criado com sucesso!")
print(f"Este arquivo contém 3 abas (Maria Santos, Carlos Lima, José Pereira)")
print(f"com um total de 10 vendas distribuídas entre elas.")

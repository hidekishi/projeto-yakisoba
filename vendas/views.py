from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from django.http import HttpResponse
from openpyxl import load_workbook, Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from .models import Venda
from .forms import VendaForm, ConsultaForm, ImportarExcelForm
import os
from django.conf import settings


def index(request):
    """Página inicial com consulta de vendas"""
    form = ConsultaForm(request.GET or None)
    vendas = Venda.objects.all()
    
    if form.is_valid():
        numero_ficha = form.cleaned_data.get('numero_ficha')
        nome_comprador = form.cleaned_data.get('nome_comprador')
        nome_vendedor = form.cleaned_data.get('nome_vendedor')
        status = form.cleaned_data.get('status')
        
        if numero_ficha:
            vendas = vendas.filter(numero_ficha=numero_ficha)
        if nome_comprador:
            vendas = vendas.filter(nome_comprador__icontains=nome_comprador)
        if nome_vendedor:
            vendas = vendas.filter(nome_vendedor__icontains=nome_vendedor)
        if status:
            if status == 'retirado':
                vendas = vendas.filter(status__iexact='retirado')
            elif status == 'pendente':
                vendas = vendas.filter(Q(status__isnull=True) | Q(status=''))
    
    context = {
        'form': form,
        'vendas': vendas,
        'total_vendas': vendas.count()
    }
    return render(request, 'vendas/index.html', context)


def editar_venda(request, pk):
    """Editar uma venda específica"""
    venda = get_object_or_404(Venda, pk=pk)
    
    if request.method == 'POST':
        form = VendaForm(request.POST, instance=venda)
        if form.is_valid():
            form.save()
            messages.success(request, 'Venda atualizada com sucesso!')
            return redirect('index')
    else:
        form = VendaForm(instance=venda)
    
    context = {
        'form': form,
        'venda': venda
    }
    return render(request, 'vendas/editar.html', context)


def marcar_retirado(request, pk):
    """Marcar uma venda como retirada"""
    venda = get_object_or_404(Venda, pk=pk)
    venda.marcar_retirado()
    messages.success(request, f'Ficha {venda.numero_ficha} marcada como retirada!')
    return redirect('index')


def desmarcar_retirado(request, pk):
    """Desmarcar uma venda como retirada"""
    venda = get_object_or_404(Venda, pk=pk)
    venda.desmarcar_retirado()
    messages.success(request, f'Status de retirado removido da ficha {venda.numero_ficha}!')
    return redirect('index')


def importar_excel(request):
    """Importar dados de um arquivo Excel"""
    if request.method == 'POST':
        form = ImportarExcelForm(request.POST, request.FILES)
        if form.is_valid():
            arquivo = request.FILES['arquivo_excel']
            sobrescrever = form.cleaned_data.get('sobrescrever', False)
            
            try:
                wb = load_workbook(arquivo)
                vendas_criadas = 0
                vendas_atualizadas = 0
                erros = []
                for ws in wb.worksheets:
                    for row_num, row in enumerate(ws.iter_rows(values_only=True), start=1):
                        if not row or len(row) < 5:
                            continue
                        try:
                            numero_ficha = int(row[0]) if row[0] and str(row[0]).isdigit() else None
                        except Exception:
                            numero_ficha = None
                        if not numero_ficha:
                            continue
                        if isinstance(row[0], str) and not row[0].isdigit():
                            continue
                        nome_comprador = str(row[1]) if row[1] else ""
                        nome_vendedor = str(row[2]) if row[2] else ""
                        status = str(row[3]) if row[3] else ""
                        observacao = str(row[4]) if row[4] else ""
                        try:
                            venda_existente = Venda.objects.filter(numero_ficha=numero_ficha).first()
                            if venda_existente:
                                if sobrescrever:
                                    venda_existente.nome_comprador = nome_comprador
                                    venda_existente.nome_vendedor = nome_vendedor
                                    venda_existente.status = status
                                    venda_existente.observacao = observacao
                                    venda_existente.save()
                                    vendas_atualizadas += 1
                            else:
                                Venda.objects.create(
                                    numero_ficha=numero_ficha,
                                    nome_comprador=nome_comprador,
                                    nome_vendedor=nome_vendedor,
                                    status=status,
                                    observacao=observacao
                                )
                                vendas_criadas += 1
                        except Exception as e:
                            erros.append(f"Erro na linha {row_num} da aba '{ws.title}': {str(e)}")
                mensagem = f"Importação concluída! {vendas_criadas} vendas criadas, {vendas_atualizadas} atualizadas."
                if erros:
                    mensagem += f" {len(erros)} erros encontrados."
                messages.success(request, mensagem)
                if erros:
                    for erro in erros[:5]:
                        messages.warning(request, erro)
                return redirect('index')
            
            except Exception as e:
                messages.error(request, f'Erro ao processar arquivo: {str(e)}')
    else:
        form = ImportarExcelForm()
    
    context = {
        'form': form
    }
    return render(request, 'vendas/importar.html', context)


def detalhes_venda(request, pk):
    """Ver detalhes de uma venda"""
    venda = get_object_or_404(Venda, pk=pk)
    context = {
        'venda': venda
    }
    return render(request, 'vendas/detalhes.html', context)


def exportar_excel(request):
    """Exportar vendas para Excel preservando formato"""
    # Criar workbook
    wb = Workbook()
    ws = wb.active
    ws.title = "Vendas Yakisoba"
    
    # Estilizar cabeçalhos
    headers = ["Número da Ficha", "Nome do Comprador", "Nome do Vendedor", "Status", "Observação"]
    ws.append(headers)
    
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_alignment = Alignment(horizontal="center", vertical="center")
    
    for cell in ws[1]:
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_alignment
    
    # Buscar vendas
    vendas = Venda.objects.all().order_by('numero_ficha')
    
    # Adicionar dados
    for venda in vendas:
        ws.append([
            venda.numero_ficha,
            venda.nome_comprador,
            venda.nome_vendedor,
            venda.status if venda.status else "",
            venda.observacao if venda.observacao else ""
        ])
    
    # Ajustar largura das colunas
    ws.column_dimensions['A'].width = 18
    ws.column_dimensions['B'].width = 25
    ws.column_dimensions['C'].width = 25
    ws.column_dimensions['D'].width = 15
    ws.column_dimensions['E'].width = 35
    
    # Criar resposta HTTP
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename=vendas_yakisoba.xlsx'
    
    wb.save(response)
    return response


def registro_rapido(request):
    """Tela para registrar retiradas rapidamente por número de ficha"""
    venda_encontrada = None
    
    if request.method == 'POST':
        numero_ficha = request.POST.get('numero_ficha')
        acao = request.POST.get('acao')
        
        if numero_ficha:
            try:
                numero_ficha = int(numero_ficha)
                venda = Venda.objects.filter(numero_ficha=numero_ficha).first()
                
                if venda:
                    if acao == 'marcar':
                        venda.marcar_retirado()
                        messages.success(request, f'✓ Ficha #{numero_ficha} - {venda.nome_comprador} marcada como RETIRADO!')
                    elif acao == 'desmarcar':
                        venda.desmarcar_retirado()
                        messages.success(request, f'✓ Ficha #{numero_ficha} - {venda.nome_comprador} desmarcada!')
                    venda_encontrada = venda
                else:
                    messages.error(request, f'✗ Ficha #{numero_ficha} não encontrada!')
            except ValueError:
                messages.error(request, 'Número de ficha inválido!')
    
    context = {
        'venda_encontrada': venda_encontrada,
        'total_retirados': Venda.objects.filter(status__iexact='retirado').count(),
        'total_pendentes': Venda.objects.filter(Q(status__isnull=True) | Q(status='')).count(),
    }
    return render(request, 'vendas/registro_rapido.html', context)

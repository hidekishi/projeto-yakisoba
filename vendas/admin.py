from django.contrib import admin
from .models import Venda


@admin.register(Venda)
class VendaAdmin(admin.ModelAdmin):
    list_display = ['numero_ficha', 'nome_comprador', 'nome_vendedor', 'status', 'data_atualizacao']
    list_filter = ['status', 'nome_vendedor', 'data_cadastro']
    search_fields = ['numero_ficha', 'nome_comprador', 'nome_vendedor']
    list_editable = ['status']
    list_per_page = 50
    
    fieldsets = (
        ('Informações da Venda', {
            'fields': ('numero_ficha', 'nome_comprador', 'nome_vendedor')
        }),
        ('Status e Observações', {
            'fields': ('status', 'observacao')
        }),
        ('Datas', {
            'fields': ('data_cadastro', 'data_atualizacao'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['data_cadastro', 'data_atualizacao']
    
    actions = ['marcar_como_retirado', 'desmarcar_retirado']
    
    def marcar_como_retirado(self, request, queryset):
        queryset.update(status='retirado')
        self.message_user(request, f"{queryset.count()} vendas marcadas como retiradas.")
    marcar_como_retirado.short_description = "Marcar como retirado"
    
    def desmarcar_retirado(self, request, queryset):
        queryset.update(status='')
        self.message_user(request, f"{queryset.count()} vendas desmarcadas.")
    desmarcar_retirado.short_description = "Desmarcar retirado"

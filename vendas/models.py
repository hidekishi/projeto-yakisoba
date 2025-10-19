from django.db import models


class Venda(models.Model):
    """
    Modelo para armazenar dados de vendas de yakisoba
    """
    numero_ficha = models.IntegerField(unique=True, verbose_name="Número da Ficha")
    nome_comprador = models.CharField(max_length=200, verbose_name="Nome do Comprador")
    nome_vendedor = models.CharField(max_length=200, verbose_name="Nome do Vendedor")
    status = models.CharField(
        max_length=50, 
        blank=True, 
        null=True,
        verbose_name="Status"
    )
    observacao = models.TextField(blank=True, null=True, verbose_name="Observação")
    data_cadastro = models.DateTimeField(auto_now_add=True, verbose_name="Data de Cadastro")
    data_atualizacao = models.DateTimeField(auto_now=True, verbose_name="Última Atualização")

    class Meta:
        verbose_name = "Venda"
        verbose_name_plural = "Vendas"
        ordering = ['numero_ficha']

    def __str__(self):
        return f"Ficha {self.numero_ficha} - {self.nome_comprador}"

    def marcar_retirado(self):
        """Marca a venda como retirada"""
        self.status = "retirado"
        self.save()

    def desmarcar_retirado(self):
        """Remove o status de retirado"""
        self.status = ""
        self.save()

    def is_retirado(self):
        """Verifica se já foi retirado"""
        return self.status and self.status.lower() == "retirado"

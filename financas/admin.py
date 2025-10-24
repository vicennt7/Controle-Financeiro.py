from django.contrib import admin
from .models import Categoria, Conta, Transacao, MetaFinanceira


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'tipo', 'usuario', 'cor']
    list_filter = ['tipo', 'usuario']
    search_fields = ['nome', 'descricao']
    list_editable = ['cor']


@admin.register(Conta)
class ContaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'tipo', 'saldo_atual', 'ativa', 'usuario']
    list_filter = ['tipo', 'ativa', 'usuario']
    search_fields = ['nome', 'descricao']
    list_editable = ['ativa']


@admin.register(Transacao)
class TransacaoAdmin(admin.ModelAdmin):
    list_display = ['descricao', 'valor', 'tipo', 'categoria', 'conta', 'data', 'status', 'usuario']
    list_filter = ['tipo', 'status', 'categoria', 'conta', 'data', 'usuario']
    search_fields = ['descricao', 'observacoes']
    date_hierarchy = 'data'
    list_editable = ['status']


@admin.register(MetaFinanceira)
class MetaFinanceiraAdmin(admin.ModelAdmin):
    list_display = ['nome', 'valor_atual', 'valor_meta', 'percentual_concluido', 'periodo', 'ativa', 'usuario']
    list_filter = ['periodo', 'ativa', 'usuario']
    search_fields = ['nome', 'descricao']
    list_editable = ['ativa']
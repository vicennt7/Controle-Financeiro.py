from django.urls import path
from . import views

urlpatterns = [
    # Páginas principais
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Transações
    path('transacoes/', views.lista_transacoes, name='lista_transacoes'),
    path('transacoes/adicionar/', views.adicionar_transacao, name='adicionar_transacao'),
    path('transacoes/<int:pk>/editar/', views.editar_transacao, name='editar_transacao'),
    path('transacoes/<int:pk>/excluir/', views.excluir_transacao, name='excluir_transacao'),
    
    # Categorias
    path('categorias/', views.lista_categorias, name='lista_categorias'),
    path('categorias/adicionar/', views.adicionar_categoria, name='adicionar_categoria'),
    path('categorias/<int:pk>/editar/', views.editar_categoria, name='editar_categoria'),
    path('categorias/<int:pk>/excluir/', views.excluir_categoria, name='excluir_categoria'),
    
    # Contas
    path('contas/', views.lista_contas, name='lista_contas'),
    path('contas/adicionar/', views.adicionar_conta, name='adicionar_conta'),
    path('contas/<int:pk>/editar/', views.editar_conta, name='editar_conta'),
    path('contas/<int:pk>/excluir/', views.excluir_conta, name='excluir_conta'),
    
    # Relatórios
    path('relatorios/', views.relatorios, name='relatorios'),
    
    # Metas Financeiras
    path('metas/', views.metas_financeiras, name='metas_financeiras'),
    path('metas/adicionar/', views.adicionar_meta, name='adicionar_meta'),
    path('metas/<int:pk>/editar/', views.editar_meta, name='editar_meta'),
    path('metas/<int:pk>/excluir/', views.excluir_meta, name='excluir_meta'),
]

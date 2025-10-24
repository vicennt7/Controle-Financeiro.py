#!/usr/bin/env python
"""
Script de teste para o aplicativo de controle financeiro
"""

import os
import sys
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'financeiro_pessoal.settings')
django.setup()

from django.contrib.auth.models import User
from financas.models import Categoria, Conta, Transacao

def criar_dados_teste():
    """Cria dados de teste para demonstração"""
    
    # Criar usuário de teste se não existir
    user, created = User.objects.get_or_create(
        username='teste',
        defaults={
            'email': 'teste@example.com',
            'first_name': 'Usuário',
            'last_name': 'Teste'
        }
    )
    if created:
        user.set_password('teste123')
        user.save()
        print("✅ Usuário de teste criado: teste/teste123")
    else:
        print("ℹ️ Usuário de teste já existe: teste/teste123")
    
    # Criar categorias de exemplo
    categorias_receita = [
        ('Salário', '#28a745'),
        ('Freelance', '#17a2b8'),
        ('Investimentos', '#ffc107'),
    ]
    
    categorias_despesa = [
        ('Alimentação', '#dc3545'),
        ('Transporte', '#6c757d'),
        ('Moradia', '#007bff'),
        ('Saúde', '#e83e8c'),
        ('Lazer', '#fd7e14'),
    ]
    
    for nome, cor in categorias_receita:
        cat, created = Categoria.objects.get_or_create(
            nome=nome,
            usuario=user,
            defaults={'tipo': 'receita', 'cor': cor, 'icone': 'fas fa-arrow-up'}
        )
        if created:
            print(f"✅ Categoria de receita criada: {nome}")
    
    for nome, cor in categorias_despesa:
        cat, created = Categoria.objects.get_or_create(
            nome=nome,
            usuario=user,
            defaults={'tipo': 'despesa', 'cor': cor, 'icone': 'fas fa-arrow-down'}
        )
        if created:
            print(f"✅ Categoria de despesa criada: {nome}")
    
    # Criar contas de exemplo
    contas = [
        ('Conta Corrente BB', 'conta_corrente', 5000.00),
        ('Cartão Nubank', 'cartao_credito', 0.00),
        ('Poupança', 'poupanca', 10000.00),
    ]
    
    for nome, tipo, saldo in contas:
        conta, created = Conta.objects.get_or_create(
            nome=nome,
            usuario=user,
            defaults={'tipo': tipo, 'saldo_inicial': saldo, 'saldo_atual': saldo}
        )
        if created:
            print(f"✅ Conta criada: {nome} - R$ {saldo:.2f}")
    
    print("\n🎉 Dados de teste criados com sucesso!")
    print("\n📋 Usuários disponíveis:")
    print("   - admin/admin123 (superusuário)")
    print("   - teste/teste123 (usuário de teste)")
    print("\n🌐 Acesse: http://127.0.0.1:8000")

if __name__ == '__main__':
    criar_dados_teste()

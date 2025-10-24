from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Sum, Q
from django.http import JsonResponse
from django.core.paginator import Paginator
from datetime import datetime, timedelta
from decimal import Decimal
import json

from .models import Categoria, Conta, Transacao, MetaFinanceira
from .forms import (
    CustomUserCreationForm, CategoriaForm, ContaForm, 
    TransacaoForm, MetaFinanceiraForm, RelatorioForm
)


def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'financas/home.html')


def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Conta criada com sucesso!')
            return redirect('dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'financas/register.html', {'form': form})


@login_required
def dashboard(request):
    # Resumo financeiro
    contas = Conta.objects.filter(usuario=request.user, ativa=True)
    total_saldo = sum(conta.saldo_atual for conta in contas)
    
    # Transações recentes
    transacoes_recentes = Transacao.objects.filter(usuario=request.user).order_by('-data', '-data_criacao')[:5]
    
    # Receitas e despesas do mês atual
    hoje = datetime.now().date()
    inicio_mes = hoje.replace(day=1)
    
    receitas_mes = Transacao.objects.filter(
        usuario=request.user,
        tipo='receita',
        data__gte=inicio_mes,
        status='realizada'
    ).aggregate(total=Sum('valor'))['total'] or Decimal('0')
    
    despesas_mes = Transacao.objects.filter(
        usuario=request.user,
        tipo='despesa',
        data__gte=inicio_mes,
        status='realizada'
    ).aggregate(total=Sum('valor'))['total'] or Decimal('0')
    
    saldo_mes = receitas_mes - despesas_mes
    
    # Metas ativas
    metas_ativas = MetaFinanceira.objects.filter(usuario=request.user, ativa=True)
    
    # Gráfico de despesas por categoria (últimos 30 dias)
    data_30_dias_atras = hoje - timedelta(days=30)
    despesas_categoria = Transacao.objects.filter(
        usuario=request.user,
        tipo='despesa',
        data__gte=data_30_dias_atras,
        status='realizada'
    ).values('categoria__nome').annotate(total=Sum('valor')).order_by('-total')[:5]
    
    context = {
        'total_saldo': total_saldo,
        'contas': contas,
        'transacoes_recentes': transacoes_recentes,
        'receitas_mes': receitas_mes,
        'despesas_mes': despesas_mes,
        'saldo_mes': saldo_mes,
        'metas_ativas': metas_ativas,
        'despesas_categoria': despesas_categoria,
    }
    
    return render(request, 'financas/dashboard.html', context)


@login_required
def lista_transacoes(request):
    transacoes = Transacao.objects.filter(usuario=request.user).order_by('-data', '-data_criacao')
    
    # Filtros
    tipo = request.GET.get('tipo')
    categoria_id = request.GET.get('categoria')
    conta_id = request.GET.get('conta')
    
    if tipo:
        transacoes = transacoes.filter(tipo=tipo)
    if categoria_id:
        transacoes = transacoes.filter(categoria_id=categoria_id)
    if conta_id:
        transacoes = transacoes.filter(conta_id=conta_id)
    
    # Paginação
    paginator = Paginator(transacoes, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Opções para filtros
    categorias = Categoria.objects.filter(usuario=request.user)
    contas = Conta.objects.filter(usuario=request.user, ativa=True)
    
    context = {
        'page_obj': page_obj,
        'categorias': categorias,
        'contas': contas,
        'filtros': {
            'tipo': tipo,
            'categoria_id': categoria_id,
            'conta_id': conta_id,
        }
    }
    
    return render(request, 'financas/lista_transacoes.html', context)


@login_required
def adicionar_transacao(request):
    if request.method == 'POST':
        form = TransacaoForm(request.POST, user=request.user)
        if form.is_valid():
            transacao = form.save(commit=False)
            transacao.usuario = request.user
            transacao.save()
            messages.success(request, 'Transação adicionada com sucesso!')
            return redirect('lista_transacoes')
    else:
        form = TransacaoForm(user=request.user)
    
    return render(request, 'financas/adicionar_transacao.html', {'form': form})


@login_required
def editar_transacao(request, pk):
    transacao = get_object_or_404(Transacao, pk=pk, usuario=request.user)
    
    if request.method == 'POST':
        form = TransacaoForm(request.POST, instance=transacao, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Transação atualizada com sucesso!')
            return redirect('lista_transacoes')
    else:
        form = TransacaoForm(instance=transacao, user=request.user)
    
    return render(request, 'financas/editar_transacao.html', {'form': form, 'transacao': transacao})


@login_required
def excluir_transacao(request, pk):
    transacao = get_object_or_404(Transacao, pk=pk, usuario=request.user)
    
    if request.method == 'POST':
        transacao.delete()
        messages.success(request, 'Transação excluída com sucesso!')
        return redirect('lista_transacoes')
    
    return render(request, 'financas/excluir_transacao.html', {'transacao': transacao})


@login_required
def lista_categorias(request):
    categorias = Categoria.objects.filter(usuario=request.user).order_by('tipo', 'nome')
    return render(request, 'financas/lista_categorias.html', {'categorias': categorias})


@login_required
def adicionar_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            categoria = form.save(commit=False)
            categoria.usuario = request.user
            categoria.save()
            messages.success(request, 'Categoria adicionada com sucesso!')
            return redirect('lista_categorias')
    else:
        form = CategoriaForm()
    
    return render(request, 'financas/adicionar_categoria.html', {'form': form})


@login_required
def editar_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk, usuario=request.user)
    
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoria atualizada com sucesso!')
            return redirect('lista_categorias')
    else:
        form = CategoriaForm(instance=categoria)
    
    return render(request, 'financas/editar_categoria.html', {'form': form, 'categoria': categoria})


@login_required
def excluir_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk, usuario=request.user)
    
    if request.method == 'POST':
        categoria.delete()
        messages.success(request, 'Categoria excluída com sucesso!')
        return redirect('lista_categorias')
    
    return render(request, 'financas/excluir_categoria.html', {'categoria': categoria})


@login_required
def lista_contas(request):
    contas = Conta.objects.filter(usuario=request.user).order_by('nome')
    return render(request, 'financas/lista_contas.html', {'contas': contas})


@login_required
def adicionar_conta(request):
    if request.method == 'POST':
        form = ContaForm(request.POST)
        if form.is_valid():
            conta = form.save(commit=False)
            conta.usuario = request.user
            conta.saldo_atual = conta.saldo_inicial
            conta.save()
            messages.success(request, 'Conta adicionada com sucesso!')
            return redirect('lista_contas')
    else:
        form = ContaForm()
    
    return render(request, 'financas/adicionar_conta.html', {'form': form})


@login_required
def editar_conta(request, pk):
    conta = get_object_or_404(Conta, pk=pk, usuario=request.user)
    
    if request.method == 'POST':
        form = ContaForm(request.POST, instance=conta)
        if form.is_valid():
            form.save()
            messages.success(request, 'Conta atualizada com sucesso!')
            return redirect('lista_contas')
    else:
        form = ContaForm(instance=conta)
    
    return render(request, 'financas/editar_conta.html', {'form': form, 'conta': conta})


@login_required
def excluir_conta(request, pk):
    conta = get_object_or_404(Conta, pk=pk, usuario=request.user)
    
    if request.method == 'POST':
        conta.delete()
        messages.success(request, 'Conta excluída com sucesso!')
        return redirect('lista_contas')
    
    return render(request, 'financas/excluir_conta.html', {'conta': conta})


@login_required
def relatorios(request):
    form = RelatorioForm(user=request.user)
    
    if request.method == 'POST':
        form = RelatorioForm(request.POST, user=request.user)
        if form.is_valid():
            periodo = form.cleaned_data['periodo']
            data_inicio = form.cleaned_data['data_inicio']
            data_fim = form.cleaned_data['data_fim']
            categoria = form.cleaned_data['categoria']
            conta = form.cleaned_data['conta']
            
            # Definir período
            hoje = datetime.now().date()
            if periodo == 'hoje':
                data_inicio = hoje
                data_fim = hoje
            elif periodo == 'semana':
                data_inicio = hoje - timedelta(days=7)
                data_fim = hoje
            elif periodo == 'mes':
                data_inicio = hoje.replace(day=1)
                data_fim = hoje
            elif periodo == 'ano':
                data_inicio = hoje.replace(month=1, day=1)
                data_fim = hoje
            
            # Filtrar transações
            transacoes = Transacao.objects.filter(
                usuario=request.user,
                data__gte=data_inicio,
                data__lte=data_fim,
                status='realizada'
            )
            
            if categoria:
                transacoes = transacoes.filter(categoria=categoria)
            if conta:
                transacoes = transacoes.filter(conta=conta)
            
            # Calcular totais
            receitas = transacoes.filter(tipo='receita').aggregate(total=Sum('valor'))['total'] or Decimal('0')
            despesas = transacoes.filter(tipo='despesa').aggregate(total=Sum('valor'))['total'] or Decimal('0')
            saldo = receitas - despesas
            
            # Despesas por categoria
            despesas_categoria = transacoes.filter(tipo='despesa').values(
                'categoria__nome', 'categoria__cor'
            ).annotate(total=Sum('valor')).order_by('-total')
            
            # Receitas por categoria
            receitas_categoria = transacoes.filter(tipo='receita').values(
                'categoria__nome', 'categoria__cor'
            ).annotate(total=Sum('valor')).order_by('-total')
            
            context = {
                'form': form,
                'transacoes': transacoes.order_by('-data'),
                'receitas': receitas,
                'despesas': despesas,
                'saldo': saldo,
                'despesas_categoria': despesas_categoria,
                'receitas_categoria': receitas_categoria,
                'data_inicio': data_inicio,
                'data_fim': data_fim,
            }
            
            return render(request, 'financas/relatorios.html', context)
    
    return render(request, 'financas/relatorios.html', {'form': form})


@login_required
def metas_financeiras(request):
    metas = MetaFinanceira.objects.filter(usuario=request.user).order_by('-data_inicio')
    return render(request, 'financas/metas_financeiras.html', {'metas': metas})


@login_required
def adicionar_meta(request):
    if request.method == 'POST':
        form = MetaFinanceiraForm(request.POST, user=request.user)
        if form.is_valid():
            meta = form.save(commit=False)
            meta.usuario = request.user
            meta.save()
            messages.success(request, 'Meta financeira adicionada com sucesso!')
            return redirect('metas_financeiras')
    else:
        form = MetaFinanceiraForm(user=request.user)
    
    return render(request, 'financas/adicionar_meta.html', {'form': form})


@login_required
def editar_meta(request, pk):
    meta = get_object_or_404(MetaFinanceira, pk=pk, usuario=request.user)
    
    if request.method == 'POST':
        form = MetaFinanceiraForm(request.POST, instance=meta, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Meta financeira atualizada com sucesso!')
            return redirect('metas_financeiras')
    else:
        form = MetaFinanceiraForm(instance=meta, user=request.user)
    
    return render(request, 'financas/editar_meta.html', {'form': form, 'meta': meta})


@login_required
def excluir_meta(request, pk):
    meta = get_object_or_404(MetaFinanceira, pk=pk, usuario=request.user)
    
    if request.method == 'POST':
        meta.delete()
        messages.success(request, 'Meta financeira excluída com sucesso!')
        return redirect('metas_financeiras')
    
    return render(request, 'financas/excluir_meta.html', {'meta': meta})
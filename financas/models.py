from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from decimal import Decimal


class Categoria(models.Model):
    TIPO_CHOICES = [
        ('receita', 'Receita'),
        ('despesa', 'Despesa'),
    ]
    
    nome = models.CharField(max_length=100)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    descricao = models.TextField(blank=True, null=True)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    cor = models.CharField(max_length=7, default='#007bff', help_text='Cor em hexadecimal')
    icone = models.CharField(max_length=50, default='fas fa-tag', help_text='Classe do Font Awesome')
    
    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        unique_together = ['nome', 'usuario']
    
    def __str__(self):
        return f"{self.nome} ({self.get_tipo_display()})"


class Conta(models.Model):
    TIPO_CHOICES = [
        ('conta_corrente', 'Conta Corrente'),
        ('poupanca', 'Poupança'),
        ('investimento', 'Investimento'),
        ('cartao_credito', 'Cartão de Crédito'),
        ('dinheiro', 'Dinheiro'),
        ('outros', 'Outros'),
    ]
    
    nome = models.CharField(max_length=100)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    saldo_inicial = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    saldo_atual = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    ativa = models.BooleanField(default=True)
    descricao = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = 'Conta'
        verbose_name_plural = 'Contas'
        unique_together = ['nome', 'usuario']
    
    def __str__(self):
        return f"{self.nome} - R$ {self.saldo_atual}"
    
    def atualizar_saldo(self):
        """Atualiza o saldo da conta baseado nas transações"""
        receitas = self.transacoes.filter(tipo='receita').aggregate(
            total=models.Sum('valor')
        )['total'] or Decimal('0')
        
        despesas = self.transacoes.filter(tipo='despesa').aggregate(
            total=models.Sum('valor')
        )['total'] or Decimal('0')
        
        self.saldo_atual = self.saldo_inicial + receitas - despesas
        self.save()


class Transacao(models.Model):
    TIPO_CHOICES = [
        ('receita', 'Receita'),
        ('despesa', 'Despesa'),
        ('transferencia', 'Transferência'),
    ]
    
    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('realizada', 'Realizada'),
        ('cancelada', 'Cancelada'),
    ]
    
    descricao = models.CharField(max_length=200)
    valor = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    tipo = models.CharField(max_length=15, choices=TIPO_CHOICES)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True)
    conta = models.ForeignKey(Conta, on_delete=models.CASCADE, related_name='transacoes')
    conta_destino = models.ForeignKey(Conta, on_delete=models.CASCADE, null=True, blank=True, related_name='transferencias_recebidas')
    data = models.DateField()
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='realizada')
    observacoes = models.TextField(blank=True, null=True)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    
    class Meta:
        verbose_name = 'Transação'
        verbose_name_plural = 'Transações'
        ordering = ['-data', '-data_criacao']
    
    def __str__(self):
        return f"{self.descricao} - R$ {self.valor} ({self.get_tipo_display()})"
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Atualiza o saldo da conta após salvar a transação
        self.conta.atualizar_saldo()
        if self.conta_destino:
            self.conta_destino.atualizar_saldo()
    
    def delete(self, *args, **kwargs):
        conta = self.conta
        conta_destino = self.conta_destino
        super().delete(*args, **kwargs)
        # Atualiza os saldos após deletar a transação
        conta.atualizar_saldo()
        if conta_destino:
            conta_destino.atualizar_saldo()


class MetaFinanceira(models.Model):
    PERIODO_CHOICES = [
        ('mensal', 'Mensal'),
        ('anual', 'Anual'),
    ]
    
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    nome = models.CharField(max_length=100)
    valor_meta = models.DecimalField(max_digits=10, decimal_places=2)
    valor_atual = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    periodo = models.CharField(max_length=10, choices=PERIODO_CHOICES)
    data_inicio = models.DateField()
    data_fim = models.DateField()
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, null=True, blank=True)
    ativa = models.BooleanField(default=True)
    descricao = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = 'Meta Financeira'
        verbose_name_plural = 'Metas Financeiras'
    
    def __str__(self):
        return f"{self.nome} - R$ {self.valor_atual}/{self.valor_meta}"
    
    @property
    def percentual_concluido(self):
        if self.valor_meta == 0:
            return 0
        return (self.valor_atual / self.valor_meta) * 100
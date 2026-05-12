from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Account(models.Model):
    name = models.CharField(max_length=255)
    balance = models.DecimalField(max_digits=10, decimal_places=2)
    note = models.TextField(blank=True, null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    active = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} - {self.balance} F CFA "
    
    def get_income_total(self):
        return self.transactions.filter(type='income').aggregate(total=models.Sum('amount'))['total'] or 0

    def get_expense_total(self):
        return self.transactions.filter(type='expense').aggregate(total=models.Sum('amount'))['total'] or 0

class Transaction(models.Model):
    TRANSACTION_TYPES = (
        ('income', 'Income'),
        ('expense', 'Expense'),
    )

    account = models.ForeignKey(
        Account, 
        on_delete=models.CASCADE,
        related_name='transactions',
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    type = models.CharField(max_length=10, choices=TRANSACTION_TYPES)
    description = models.TextField(blank=True, null=True)
    date = models.DateTimeField(auto_now_add=True)
    icon = models.CharField(max_length=255, blank=True, null=True)
    color = models.CharField(max_length=7, blank=True, null=True)  # Hex color code
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name='transactions',
    )

    def __str__(self):
        return f"{self.type.capitalize()} of {self.amount} F CFA on {self.date.strftime('%Y-%m-%d %H:%M:%S')}"
    
    def make(self):
        if self.type == 'income':
            self.account.balance += self.amount
            self.color = "#4ade80"  # Green for income
            self.icon = "fa-solid fa-arrow-up"  # Up arrow for income
        elif self.type == 'expense':
            self.account.balance -= self.amount
            self.color = "#f87171"  # Red for expense
            self.icon = "fa-solid fa-arrow-down"  # Down arrow for expense
        self.account.save()

    def save(self, *args, **kwargs):
        if not self.pk:  # Only make the transaction if it's a new instance
            self.make()
        super().save(*args, **kwargs)
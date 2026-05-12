from django.contrib import admin

from .models import Account, Transaction

# Register your models here.

@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ('name', 'balance', 'user', 'created_at', 'updated_at', 'active')
    list_filter = ('user', 'created_at', 'updated_at', 'active')
    search_fields = ('name', 'user__username')

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('account', 'amount', 'type', 'user', 'date')
    list_filter = ('account', 'type', 'date')
    search_fields = ('description', 'account__name')
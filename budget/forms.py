from django import forms

from .models import Account, Transaction

class AccountForm(forms.ModelForm):
    
    class Meta:
        model = Account
        fields = ("name", "balance", "active", "note")
        widgets = {
            "name": forms.TextInput(attrs={"class": "input"}),
            "balance": forms.NumberInput(attrs={"class": "input"}),
            "active": forms.CheckboxInput(attrs={"class": "switch"}),
            "note": forms.Textarea(attrs={"rows": 6, "class": "textarea"}),
        }


class TransactionForm(forms.ModelForm):
    
    class Meta:
        model = Transaction
        fields = ("amount", "type", "description")
        widgets = {
            "amount": forms.NumberInput(attrs={"class": "input"}),
            "type": forms.Select(attrs={"class": "select"}),
            "description": forms.Textarea(attrs={"rows": 4, "class": "textarea"}),
        }
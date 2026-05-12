from django.shortcuts import render, redirect
from django.views import generic
from django.urls import reverse_lazy
from django.views.generic.detail import SingleObjectMixin

from .models import Account, Transaction
from .forms import AccountForm, TransactionForm

def select_active_account(request):
    if request.method == "POST":
        account_id = request.POST.get("account_id")
        try:
            account = Account.objects.get(id=account_id, user=request.user)
            Account.objects.update(active=False)  # Désactive tous les comptes
            account.active = True  # Active le compte sélectionné
            account.save()
        except Account.DoesNotExist:
            pass  # Gérer le cas où le compte n'existe pas si nécessaire
    return redirect("budget:dashboard")

# Create your views here.
class DashboardView(SingleObjectMixin, generic.ListView):
    paginate_by = 10
    template_name = 'budget/dashboard.html'
    
    def get(self, request, *args, **kwargs):
        active_account = Account.objects.filter(
            active=True, 
            user=request.user
        ).first()
        if not active_account:
            return redirect("budget:account_new")
        self.object = active_account
        return super().get(request, *args, **kwargs)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["account"] = self.object
        return context
    
    def get_queryset(self):
        return self.object.transactions.order_by("-date")
    
    

class AccountListView(generic.ListView):
    model = Account


class AccountCreateView(generic.CreateView):
    model = Account
    form_class = AccountForm
    success_url = reverse_lazy("budget:dashboard")

    def form_valid(self, form):
        Account.objects.filter(user=self.request.user).update(active=False)
        form.instance.user = self.request.user
        form.instance.active = True
        return super().form_valid(form)


# Transaction views

class TransactionListView(generic.ListView):
    model = Transaction
    paginate_by = 10

    def get_queryset(self):
        queryset = Transaction.objects.filter(user=self.request.user).order_by("-date")
        return queryset



class TransactionCreateView(generic.CreateView):
    model = Transaction
    form_class = TransactionForm
    success_url = reverse_lazy("budget:dashboard")

    def form_valid(self, form):
        active_account = Account.objects.filter(active=True).first()
        if active_account:
            form.instance.account = active_account
            form.instance.user = self.request.user
            return super().form_valid(form)
        else:
            form.add_error(None, "Aucun compte actif trouvé.")
            return self.form_invalid(form)


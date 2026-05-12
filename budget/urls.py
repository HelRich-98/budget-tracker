from django.urls import path

from . import views

app_name = "budget"

urlpatterns = [
    path(
        "dashboard/",
        views.DashboardView.as_view(),
        name="dashboard",
    ),
    path(
        "accounts/",
        views.AccountListView.as_view(),
        name="account_list",
    ), 
    path(
        "account/new/",
        views.AccountCreateView.as_view(),
        name="account_new",
    ),
    path(
        "account/select/",
        views.select_active_account,
        name="select_active_account",
    ),
    path(
        "transactions/",
        views.TransactionListView.as_view(),
        name="transaction_list",
    ),
    path(
        "transaction/new/",
        views.TransactionCreateView.as_view(),
        name="transaction_new",
    ),
]

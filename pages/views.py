from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_not_required


@login_not_required
def home(request):
    if request.user.is_authenticated:
        return redirect('budget:dashboard')
    return render(request, "pages/index.html")

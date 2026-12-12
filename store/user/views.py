from django.contrib.auth import login
from django.shortcuts import render, redirect
from .forms import RegisterUserForm

def register(request):
    if request.method == 'POST':
        form = RegisterUserForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('product:home')
    else:
        form = RegisterUserForm()

    return render(request, 'users/register.html', {'form': form})
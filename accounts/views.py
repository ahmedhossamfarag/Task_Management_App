from django.shortcuts import render, redirect
from accounts.models import CustomUserCreationForm

# Create your views here.
def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        return render(request, 'registration/signup.html', {'form': form})
    return render(request, 'registration/signup.html', {'form': CustomUserCreationForm()})
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.db.models import Q
from .models import Ticket

# Регистрация
def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('tickets_list')
    else:
        form = UserCreationForm()
    return render(request, 'tickets/signup.html', {'form': form})

# Вход
class CustomLoginView(LoginView):
    template_name = 'tickets/login.html'

# Выход
class CustomLogoutView(LogoutView):
    next_page = 'tickets_list'  # куда перенаправить после выхода

# Список билетов
def tickets_list(request):
    q_origin = request.GET.get('origin','').strip()
    q_dest = request.GET.get('destination','').strip()
    qs = Ticket.objects.all().order_by('depart_date')
    if q_origin or q_dest:
        qs = qs.filter(
            Q(origin__icontains=q_origin) & Q(destination__icontains=q_dest)
            if q_origin and q_dest else
            (Q(origin__icontains=q_origin) | Q(destination__icontains=q_dest))
        )
    return render(request, 'tickets/list.html', {'tickets': qs})

# Детали билета (оплата)
def ticket_detail(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    return render(request, 'tickets/tickets_detail.html', {'ticket': ticket})

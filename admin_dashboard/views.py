from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from ticket_page.models import Ticket
from main_page.models import Service

# Create your views here.
@login_required
def dashboard_home(request):
    total_users = User.objects.count()
    total_tickets = Ticket.objects.count()
    total_services = Service.objects.count()
    
    recent_tickets = Ticket.objects.order_by('-id')[:5]
    
    context = {
        'total_users': total_users,
        'total_tickets': total_tickets,
        'total_services': total_services,
        'recent_tickets': recent_tickets,
    }
    return render(request, 'admin_dashboard/home.html', context)

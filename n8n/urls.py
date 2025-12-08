from django.urls import path
from . import views

urlpatterns = [
    path('webhook/', views.webhook_receiver, name='n8n_webhook'),
    path('config/', views.configuration_view, name='n8n_config'),
]

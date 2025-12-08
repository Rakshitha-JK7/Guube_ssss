from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from .models import WebhookLog
import json

# Create your views here.
@csrf_exempt
def webhook_receiver(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            WebhookLog.objects.create(
                source='n8n',
                payload=data
            )
            return JsonResponse({'status': 'success', 'message': 'Webhook received'}, status=200)
        except json.JSONDecodeError:
            return JsonResponse({'status': 'error', 'message': 'Invalid JSON'}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Method not allowed'}, status=405)

@login_required
def configuration_view(request):
    logs = WebhookLog.objects.order_by('-received_at')[:10]
    return render(request, 'n8n/config.html', {'logs': logs})

from django.http import JsonResponse
from django.views.decorators.http import require_GET


@require_GET
def health(request):
    """Liveness check: confirms the app process can answer requests."""
    return JsonResponse({"status": "ok"})

from django.http import JsonResponse


def status(request):
    return JsonResponse({
        "status": "ok",
        "message": "Backend is running",
    })

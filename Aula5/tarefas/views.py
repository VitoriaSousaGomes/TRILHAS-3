from django.http import JsonResponse

def ola(request):
    return JsonResponse({"mensagem": "Olá, eu sou o avestruz e estou te seduzindo"})

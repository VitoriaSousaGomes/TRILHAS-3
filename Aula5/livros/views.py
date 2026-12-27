from django.shortcuts import get_list_or_404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Livro
from .serializers import LivroSerializers


@api_view(["GET", "POST"])
def livro_lista(request):
    #GET
    if request.method == "GET":
        livros = Livro.objects.all()
        autor = request.query_params.get("autor")
        if autor:
            livros = livros.filter(autor_icontains=autor)
        return Response(LivroSerializers(livros,many=True).data)

    #POST
    serializers = LivroSerializers(data=request.data)
    serializers.is_valid(raise_exception=True)
    serializers.save()
    return Response(serializers.data, status=status.HTTP_201_CREATED)
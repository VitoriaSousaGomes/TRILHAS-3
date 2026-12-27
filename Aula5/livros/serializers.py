from rest_framework import serializers

from .models import Livro

class LivroSerializers(serializers.ModelSerializer):
    class Meta:
        model = Livro
        fields = ["id", "titulo", "autor", "editora", "paginas", "lido", "criado_em"]
        read_only_fields = ["id", "criado_em"] 


        def validate_paginas(self, value):
            if value < 1:
                raise serializers.ValidationError("O livro precis ter pelo menos uma pagina!")
            return value
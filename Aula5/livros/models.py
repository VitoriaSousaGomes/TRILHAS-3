from django.db import models

class Livro(models.Model): 
    titulo = models.CharField(max_length=150)
    autor = models.CharField(max_length=150)
    editora = models.CharField(max_length=150)
    paginas = models.PositiveIntegerField(default=1)
    lido = models.BooleanField(default=False)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"{self.titulo} - {self.autor}"


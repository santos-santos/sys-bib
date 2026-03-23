from django.contrib.auth.models import AbstractUser
from django.db import models

class Autor(AbstractUser):
    telefone = models.CharField(max_length=20, blank=True, null=True)
    data_nascimento = models.DateField(blank=True, null=True)

    TIPO_USUARIO = (
        ('admin', 'administrador'),
        ('cliente', 'Cliente'),
        ('funcionario', 'funcionário'),
        ('autor', 'Autor'),
    )

    tipo_usuario = models.CharField(
        max_length=20,
        choices=TIPO_USUARIO,
        default='cliente'
    )

    def __str__(self):
        return self.username
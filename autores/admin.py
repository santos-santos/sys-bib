from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Autor


@admin.register(Autor)
class AutorAdmin(UserAdmin):
    list_display = (
        'username',
        'first_name',
        'last_name',
        'email',
        'telefone',
        'tipo_usuario',
        'is_staff'
    )

    search_fields = (
        'username',
        'first_name',
        'last_name',
        'email'
    )

    list_filter = (
        'tipo_usuario',
        'is_staff',
        'is_superuser',
        'is_active'
    )

    fieldsets = UserAdmin.fieldsets + (
        ('Informações adicionais', {
            'fields': (
                'telefone',
                'data_nascimento',
                'tipo_usuario'
            )
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informações adicionais', {
            'fields': (
                'telefone',
                'data_nascimento',
                'tipo_usuario'
            )
        }),
    )
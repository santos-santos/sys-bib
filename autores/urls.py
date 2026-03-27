from django.urls import path
from . import views

app_name = 'autores' 

urlpatterns = [
    path('lista/', views.lista_autor, name='lista'),
    path('criar/', views.criar_autor, name='criar'),
    path('excluir/<int:pk>/', views.excluir_autor, name='excluir'),
    path('editar/<int:pk>/', views.editar_autor, name='editar'),
    path('cadastro/', views.cadastro, name='cadastro'),
]
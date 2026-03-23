from django.urls import path
from . import views

app_name = 'categorias'

urlpatterns = [
    path('criar/', views.criar_categoria, name='criar'),
    path('excluir/<int:pk>/',views.excluir_categoria, name='excluir'),
    path('editar/<int:pk>/',views.editar_categoria, name='editar'),
    path('lista/',views.lista_categorias, name='lista'),
    
]
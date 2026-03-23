from django.shortcuts import get_object_or_404, render, redirect
from categorias.models import Categoria
from .forms import CategoriaForm
#crud = consulatr= r de leotura + u de upadate + d de delete

def excluir_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == "POST":
        categoria.delete()
        return redirect("categorias:lista")
    return render(
        request,
        "categorias/excluir_categoria.html",
        {"categoria": categoria},
    )


def editar_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)

    if request.method == "POST":
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            return redirect("categorias:lista")
    else:
        form = CategoriaForm(instance=categoria)

    return render(
        request,
        "categorias/form_categoria.html",
        {"form": form, "titulo": "Editar Categoria"},
    )

def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(
        request,
        "categorias/lista_categorias.html",
        {"categorias": categorias},
    )

def criar_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categorias:lista')
    else:
        form = CategoriaForm()

    return render(request, 'categorias/criar.html', 
    {"form": form}
    ) 



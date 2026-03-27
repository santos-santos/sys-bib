from django.shortcuts import get_object_or_404, render, redirect
from autores.models import Autor
from .forms import AutorChangeForm, AutorCreationForm, CadastroForm
from django.db.models import Q 
from django.contrib.auth import login


#CRUD = Consultar + R de Leitura + U de Updade + D de delete
def excluir_autor(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == "POST":
        autor.delete()
        return redirect("autores:lista")
    return render(
        request,
    "autores/autores/excluir_autores.html",
    {"autor": autor},
    )

def detalhes(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    return render(
      request,
      "detalhes.html",  
      {"autor": autor},
    )
    

def editar_autor(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == "POST":
        form = AutorChangeForm(request.POST, instance=autor)
        if form.is_valid():
            form.save()
            return redirect("autores:lista")
    else:
        form = AutorChangeForm(instance=autor)
    return render(
        request,
        "autores/autores/form_autores.html",
        {"form": form, "titulo": "Editar autor"}
    )
        

def lista_autor(request):
    autores = Autor.objects.all()
    nome = request.GET.get("nome")
    tipo = request.GET.get("tipo")
    if nome: 
        autores = autores.filter(
            Q( first_name__icontains=nome) |
            Q( last_name__icontains=nome ) |
            Q( username__icontains=nome )
        )
    if tipo:
        autores = autores.filter(tipo_usuario=tipo)
    context = {
        "autores":autores,
        "tipos_usuario":Autor.TIPO_USUARIO, # para popular o select
    }
    return render(
        request,
        "autores/lista_autores.html",
        context,
    )

def inicio(request):
    autores = Autor.objects.all()
    return render(
        request,
        "autores/lista_autores.html",
        {"autores": autores},
    )

def criar_autor(request):
    if request.method == 'POST':
        form = AutorCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('autores:lista')
    else:
        form = AutorCreationForm()
    return render(request, 'autores/criar_autores.html', {
        'form': form, 'titulo': 'cadastro de pessoa'
    })
def cadastro(request):
    if request.method == "POST":
        form = CadastroForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.tipo_usuario = "cliente"
            user.save()
            login(request, user)
            return redirect("livros:home")
    else:
        form = CadastroForm()
        return render(request, "auth/cadastro.html", {"form": form})
        
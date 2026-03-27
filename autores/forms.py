from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import Autor
from django.utils.text import slugify

class CadastroForm(forms.ModelForm):
     password = forms.CharField(widget=forms.PasswordInput)

     class Meta:
          model = Autor
          fields = ["username", "first_name", "last_name", "email", "password"]

class AutorCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Autor
        # Adicionamos os campos extras do seu model aos campos padrão do User
        fields = UserCreationForm.Meta.fields + ('first_name', 'last_name', 'email', 'telefone', 'data_nascimento', 'tipo_usuario','password1','password2')

        
def save(self, commit = True):
    user = super().save( commit= False)
    # geração automatica do usarname
    first = slugify(self.cleaned_data ['first_name'])
    last = slugify(self.cleaned_data ['last_name'])
    base_username = f"{first}.{last}"
    username = base_username
    counter  += 1
    while Autor.objects.filter(username = username ).exists():
        username = f"{base_username}{counter}"
        counter +=1
    user. username = username
    if commit:
            user.save()
    return user      

class AutorChangeForm(UserChangeForm):
    password = None 
    class Meta:
        model = Autor
        fields = ('first_name', 'last_name', 'email', 'telefone', 'data_nascimento', 'tipo_usuario')
        widgets = {
            'data_nascimento': forms.DateInput(attrs={'type': 'date'}),
        }
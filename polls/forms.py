from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile

# Создаем кастомную форму регистрации, расширяя стандартную UserCreationForm
class UserRegisterForm(UserCreationForm):
    #Создаем обязательное поле для email
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

# Форма для загрузки аватара пользователя
class AvatarUploadForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['avatar']


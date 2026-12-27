from django.contrib.auth.forms import UserChangeForm, UserCreationForm
from django import forms

from users.models import CustomUser


class UserProfileForm(UserChangeForm):
    """ Форма редактирования профиля """
    password = None
    number = forms.CharField(max_length=15, required=False, help_text='Не обязательно для заполнения')

    class Meta:
        model = CustomUser
        fields = ('first_name', 'last_name', 'number', 'city', 'photo')



    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'

        self.fields['first_name'].widget.attrs['placeholder'] = 'Введите имя'
        self.fields['last_name'].widget.attrs['placeholder'] = 'Введите фамилию'
        self.fields['number'].widget.attrs['placeholder'] = 'Введите номер'
        self.fields['city'].widget.attrs['placeholder'] = 'Введите город'
        self.fields['photo'].label ='загрузите фото'

    def clean_number(self):
        """ Проверка номера телефона, чтобы состоял только из цифр """
        phone_number = self.cleaned_data.get('number')
        if phone_number and not phone_number.isdigit():
            raise forms.ValidationError('Номер телефона должен состоять только из цифр')
        return phone_number



class CustomUserCreationForm(UserCreationForm):
    """ Форма регистрации пользователя """
    number = forms.CharField(max_length=15, required=False, help_text='Не обязательно для заполнения')
    username = forms.CharField(max_length=50, required=True)
    usable_password= None

    class Meta:
        model = CustomUser
        fields = ('email', 'username', 'first_name', 'last_name', 'number', 'password1', 'password2')


    def clean_number(self):
        """ Проверка номера телефона, чтобы состоял только из цифр """
        phone_number = self.cleaned_data.get('number')
        if phone_number and not phone_number.isdigit():
            raise forms.ValidationError('Номер телефона должен состоять только из цифр')
        return phone_number
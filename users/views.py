from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import UpdateView, CreateView

from users.forms import UserProfileForm, CustomUserCreationForm
from users.models import CustomUser




class RegisterUserView(CreateView):
    """ Регистрация пользователя """

    form_class = CustomUserCreationForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('diary:base')


class UserUpdateView(LoginRequiredMixin, UpdateView):
     """ Редактирование профиля """

     model = CustomUser
     form_class = UserProfileForm
     template_name = 'users/customuser_form.html'
     success_url = reverse_lazy('diary:base')

     def get_object(self, queryset=None): # берем текущего пользователя
         return self.request.user




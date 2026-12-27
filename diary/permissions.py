from django.contrib.auth.mixins import UserPassesTestMixin


class IsOwnerMixin(UserPassesTestMixin):

    """ Проверяет является ли пользователь владельцем"""

    def test_func(self):
        obj = self.get_object()

        return obj.user == self.request.user

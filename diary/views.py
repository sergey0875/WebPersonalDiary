from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy, reverse
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView

from diary.models import Entry, Category, Comment
from diary.permissions import IsOwnerMixin
from django.db.models import Q




class EntryCreateView(LoginRequiredMixin, CreateView):
    model = Entry
    fields = ['title', 'content', 'category', 'mood', 'is_public']
    template_name = 'diary/entry_list.html'
    success_url = reverse_lazy('diary:base')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class EntryListView(ListView):
    model = Entry
    template_name = 'diary/base.html'
    context_object_name = 'entries'

    def get_queryset(self):  # показывает только записи этого пользователя
        if not self.request.user.is_authenticated:
            return Entry.objects.none()

        queryset = Entry.objects.filter(user=self.request.user).order_by('-created_at')

        # Получаем поисковый запрос из URL
        query = self.request.GET.get('q', '').strip()
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) | Q(content__icontains=query)
            )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Передаем запрос в шаблон, чтобы он оставался в поле ввода
        context['search_query'] = self.request.GET.get('q', '')
        return context



class EntryDetailView(DetailView):
    model = Entry

    template_name = 'diary/entry_detail.html'
    fields = ['title', 'content', 'category', 'mood', 'is_public', 'entry_date']
    success_url = reverse_lazy('diary:base')





class EntryUpdateView(LoginRequiredMixin, IsOwnerMixin, UpdateView):
    model = Entry
    fields = ['title', 'content', 'category', 'mood', 'is_public']
    def get_success_url(self):
        return reverse_lazy('diary:entry_detail', kwargs={'pk': self.object.pk})




class EntryDeleteView(LoginRequiredMixin, IsOwnerMixin, DeleteView):
    model = Entry
    success_url = reverse_lazy('diary:base')





class PublicFeedListView(ListView):
    model = Entry
    template_name = 'diary/public_feed.html'
    context_object_name = 'entries'
    paginate_by = 10


    def get_queryset(self):  # Показываем только публичные записи

        return Entry.objects.filter(is_public=True).order_by('-created_at')

    def get_context_data(self, **kwargs): # Передаём список всех публичных записей для отображения в ленте
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        return context





class PublicDetailFeed(DetailView):
    model = Entry
    template_name = 'diary/public_detail.html'
    fields = ['title', 'content', 'category', 'mood']
    success_url = reverse_lazy('public')

    def get_object(self, queryset=None):  # Подсчет просмотров.

        obj = super().get_object(queryset=queryset)
        obj.views_count += 1
        obj.save(update_fields=['views_count'])

        return obj

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comments'] = Comment.objects.filter(entry=self.object)
        return context

    def get_success_url(self):
        return reverse('diary:public_detail', kwargs={'pk': self.kwargs['pk']})


@login_required
@require_POST
def unpublish_entry(request, pk):
    entry = get_object_or_404(Entry, pk=pk)

    # Проверяем, что это автор, модератор ИЛИ суперпользователь (админ)
    is_moderator = request.user.groups.filter(name__iexact='Moderators').exists()
    if entry.user != request.user and not is_moderator and not request.user.is_superuser:
        raise PermissionDenied

    entry.is_public = False
    entry.save(update_fields=['is_public'])
    return redirect('diary:public')




class CommentCreateView(LoginRequiredMixin, CreateView):
    model = Comment
    fields = ["text"]

    def form_valid(self, form):

        entry = get_object_or_404(Entry, pk=self.kwargs['pk']) # Находим запись, к которой пишется комментарий
        form.instance.entry = entry # Привязываем запись и текущего пользователя к комментарию
        form.instance.user = self.request.user
        return super().form_valid(form)


    def get_success_url(self):
        # Возвращаем пользователя обратно на страницу этой записи
        return reverse('diary:public_detail', kwargs={'pk': self.kwargs['pk']})


class CommentDeleteView(LoginRequiredMixin, IsOwnerMixin, DeleteView):
    model = Comment
    template_name = 'diary/comment_confirm_delete.html'

    def get_success_url(self):
        # Возвращаем пользователя обратно на публичную страницу той записи, где был комментарий
        return reverse('diary:public_detail', kwargs={'pk': self.object.entry.pk})

    def test_func(self):
        comment = self.get_object()
        return (
                comment.user == self.request.user
                or self.request.user.has_perm('diary.delete_comment')
        )
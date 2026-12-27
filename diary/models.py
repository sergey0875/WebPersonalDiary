from django.conf import settings
from django.db import models
from django.db.models import DateTimeField


class Category(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='categories')
    name= models.CharField(max_length=100)
    color = models.CharField(max_length=7, default="#3B82F6")

    def __str__(self):
        return self.name


    class Meta:
        unique_together = ("user", "name")
        verbose_name = "Категория"
        verbose_name_plural = "Категории"




class Entry(models.Model):
    """Основная запись в дневнике."""

    class Mood(models.IntegerChoices):
        AWFUL = 1, "Ужасно"
        BAD = 2, "Плохо"
        NEUTRAL = 3, "Нормально"
        GOOD = 4, "Хорошо"
        GREAT = 5, "Отлично"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="entries",
        verbose_name="Автор",
    )
    title = models.CharField("Заголовок", max_length=200, blank=True)
    content = models.TextField("Текст записи")
    mood = models.PositiveSmallIntegerField(
        "Настроение",
        choices=Mood.choices,
        default=Mood.NEUTRAL,null=True, blank=True,
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="entries",
        verbose_name="Категория",
    )

    entry_date = models.DateField(blank=True, null=True , verbose_name="Дата события")
    is_public = models.BooleanField("Публичная запись", default=False)
    created_at = models.DateTimeField("Создано", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлено", auto_now=True)
    views_count = models.PositiveIntegerField(default=0, verbose_name='количество просмотров')



    class Meta:
        verbose_name = "Запись"
        verbose_name_plural = "Записи"
        ordering = ["-entry_date", "-created_at"]

    def __str__(self):
        return self.title or f"Запись от {self.entry_date}"



class Comment(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE, related_name='comment')
    entry=models.ForeignKey(Entry, on_delete=models.CASCADE,
        related_name='comments')
    text=models.TextField()
    created_at=models,DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"Комментарии от {self.user} к {self.entry}"


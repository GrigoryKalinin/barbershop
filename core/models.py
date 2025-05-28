from email.mime import image
from os import name
from time import timezone
from django import db
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.utils import timezone

class Order(models.Model):

    # Статусы заказов
    STATUS_CHOICES = [
        ("not_approved", "Не подтвержден"),
        ("moderated", "Прошёл модерацию"),
        ("spam", "Спам"),
        ("approved", "Подтвержден"),
        ("completed", "Выполнен"),
        ("canceled", "Отменен"),
        ("in_awaiting", "В ожидании"),
    ]

    client_name = models.CharField(max_length=100, verbose_name="Имя клиента")
    phone = models.CharField(max_length=20, verbose_name="Телефон", db_index=True)
    comment = models.TextField(blank=True, verbose_name="Комментарий", db_index=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default="not_approved", verbose_name="Статус")
    date_created = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    date_updated = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
    master = models.ForeignKey("Master", on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Мастер")
    services = models.ManyToManyField("Service", related_name="orders", verbose_name="Услуги")
    appointment_data = models.DateTimeField(default=timezone.now,verbose_name="Дата и время записи")

    def __str__(self):
        return f'{self.client_name} - {self.phone}'

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"

        indexes = [
            models.Index(fields=['client_name', 'phone', 'comment',]),
            models.Index(fields=['status', 'date_created']),
        ]


class Master (models.Model):
    name = models.CharField(max_length=150, verbose_name="Имя")
    photo = models.ImageField(upload_to='masters/', blank=True, verbose_name='Фото')
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    address = models.CharField(max_length=255, verbose_name="Адрес")
    experience = models.PositiveIntegerField(verbose_name="Стаж работы", help_text="В годах")
    services = models.ManyToManyField('Service', related_name='masters', verbose_name="Услуги")
    is_active = models.BooleanField(default=True, verbose_name="Активен", db_index=True)

    def __str__(self):
        return f'{self.name} с опытом {self.experience} лет'
    
    def get_average_rating(self):
        reviews = self.review_set.filter(is_published=True)
        if reviews.exists():
            return round(reviews.aggregate(avg_rating=models.Avg('rating'))['avg_rating'], 1)
        return 0
    
    def get_reviews_count(self):
        return self.review_set.filter(is_published=True).count()
    
    class Meta:
        verbose_name = "Мастер"
        verbose_name_plural = "Мастера"

        indexes = [
            models.Index(fields=['name', 'is_active']),
        ]

class Service(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(blank=True, verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    duration = models.PositiveIntegerField(verbose_name="Продолжительность", help_text="В минутах", default=60)
    is_popular = models.BooleanField(default=False, verbose_name="Популярная услуга", db_index=True)
    image = models.ImageField(upload_to='services/', blank=True, verbose_name="Изображение")

    def __str__(self):
        return f'{self.name} - {self.price} руб.'

    class Meta:
        verbose_name = "Услуга"
        verbose_name_plural = "Услуги"

class Review(models.Model):
    text = models.TextField(verbose_name="Отзыв")
    client_name = models.CharField(max_length=100, verbose_name="Имя клиента")
    master = models.ForeignKey("Master", on_delete=models.CASCADE, verbose_name="Мастер")
    photo = models.ImageField(upload_to='reviews/', blank=True, null=True, verbose_name="Фото")
    create_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], default=5, verbose_name="Оценка", db_index=True)
    is_published = models.BooleanField(default=False, verbose_name="Опубликован", db_index=True)

    def __str__(self):
        return f'Отзыв от {self.client_name} на услугу {self.master.name} c оценкой {self.rating}'

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"

        indexes = [
            models.Index(fields=['master', 'rating']),
        ]
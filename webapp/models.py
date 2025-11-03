from django.db import models


class Category(models.Model):
    name = models.CharField(
        max_length=80,
        unique=True,
        null=False,
        blank=False,
        verbose_name='Наименование категории'
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name='Описание категории'
    )

    def __str__(self):
        return f'{self.id}- {self.name}'


class Product(models.Model):
    name = models.CharField(
        max_length=80,
        null=False,
        blank=False,
        verbose_name='Наименование товара'
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name='Описание товара'
    )
    category = models.ForeignKey(
    'webapp.Category',
        on_delete=models.RESTRICT,
        related_name='products',
        verbose_name='Категория',
        null=False,
        blank=False
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Стоимость'
    )
    image = models.URLField(
        verbose_name='Изображение (ссылка)',
        null=False,
        blank=False
    )

    def __str__(self):
        return f'{self.id}- {self.name}'


from django.db import models


class Buyer(models.Model):
    name = models.CharField('Имя', max_length=100)
    email = models.EmailField('Email')

    class Meta:
        verbose_name = 'Покупатель'
        verbose_name_plural = 'Покупатели'

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField('Название', max_length=100)
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'

    def __str__(self):
        return self.name


class Cart(models.Model):
    buyer = models.ForeignKey(Buyer, on_delete=models.CASCADE, verbose_name='Покупатель')
    products = models.ManyToManyField(Product, blank=True, verbose_name='Товары')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    status = models.CharField('Статус', max_length=50, default='новая')

    class Meta:
        verbose_name = 'Корзина'
        verbose_name_plural = 'Корзины'

    def __str__(self):
        return f'Корзина {self.pk}'

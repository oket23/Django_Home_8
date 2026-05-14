from django.db import models

class Buyer(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Ім'я")
    last_name = models.CharField(max_length=50, verbose_name="Прізвище")
    phone = models.CharField(max_length=20, verbose_name="Контактний телефон")
    email = models.EmailField(verbose_name="Email")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Seller(models.Model):

    class PositionChoces(models.TextChoices):
        SELLER = 'SL', 'Продавець'
        MAIN_SELLER = 'MS', 'Головний продавець'
        HEAD_OF_SALES = 'HS', 'Керівник відділу продажів'

    first_name = models.CharField(max_length=50, verbose_name="Ім'я")
    last_name = models.CharField(max_length=50, verbose_name="Прізвище")
    phone = models.CharField(max_length=20, verbose_name="Контактний телефон")
    email = models.EmailField(verbose_name="Email")
    hire_date = models.DateField(verbose_name="Дата працевлаштування")
    position = models.CharField(max_length=2, choices=PositionChoces.choices,
                                default=PositionChoces.SELLER, verbose_name="Посада")

    def __str__(self):
        return  f"{self.first_name} {self.last_name} ({self.get_position_display()}"

class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва товару")
    description = models.TextField(verbose_name="Опис товару")
    stock_quantity = models.PositiveIntegerField(default=0, verbose_name="Кількість товару")

    def __str__(self):
        return f"{self.name}"

class Sale(models.Model):
    buyer = models.ForeignKey(Buyer, on_delete=models.SET_NULL, null=True, related_name="purchases",
                              verbose_name="Покупець")
    seller = models.ForeignKey(Seller, on_delete=models.SET_NULL, null=True, related_name="sales",
                               verbose_name="Продавець")
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, related_name="sales",
                               verbose_name="Товар")

    sale_date = models.DateTimeField(auto_now_add=True, verbose_name="Дата продажу")
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Сума продажу")

    def __str__(self):
        return f"Продаж {self.product.name} покупцю {self.buyer.last_name} (Сума: {self.amount})"



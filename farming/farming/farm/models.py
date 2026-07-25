from django.db import models

class Farmer(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    address = models.TextField()

    def __str__(self):
        return self.name


class Produce(models.Model):
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    UNIT_CHOICES = [
        ('KG', 'Kilogram (kg)'),
        ('G', 'Gram (g)'),
        ('PCS', 'Piece (pcs)'),
        ('BOX', 'Box'),
        ('LTS', 'Liter (L)'),
    ]
    unit = models.CharField(max_length=5, choices=UNIT_CHOICES, default='KG')

    def __str__(self):
        return self.product_name


class Sale(models.Model):
    produce = models.ForeignKey(Produce, on_delete=models.CASCADE)
    buyer_name = models.CharField(max_length=100)
    quantity_sold = models.IntegerField()
    sale_date = models.DateField(auto_now_add=True)
    def __str__(self):
        return self.buyer_name

from django.db import models

class Order(models.Model):
    customer_name = models.CharField(max_length=100)
    product_name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    order_date = models.DateField(auto_now_add=True)

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Processing', 'Processing'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    # Automatically updates whenever the order is saved
    updated_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.customer_name
        
class Cart(models.Model):

    user = models.ForeignKey(Farmer,on_delete=models.CASCADE)

    produce = models.ForeignKey(Produce,on_delete=models.CASCADE)

    quantity = models.IntegerField(default=1)

    def __str__(self):
        return self.user.username


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name        
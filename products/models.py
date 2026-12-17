from django.db import models



class Product(models.Model):
    name = models.CharField("Nomi", max_length=200)
    description = models.TextField("Tavsif", blank=True)
    price = models.DecimalField("Narxi", max_digits=12, decimal_places=2)
    quantity = models.PositiveIntegerField("Miqdori", default=0)
    created_at = models.DateTimeField("Yaratilgan", auto_now_add=True)
    updated_at = models.DateTimeField("Yangilangan", auto_now=True)


    class Meta:
        ordering = ['-created_at']
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"



    def __str__(self):
        return self.name
from django.db import models

# Create your models here.
class Book(models.Model):
    id=models.AutoField(primary_key=True)
    bname=models.CharField(max_length=20)
    aname=models.CharField(max_length=20)
    price=models.FloatField()
    copies=models.IntegerField()
    class Meta:
        db_table="book"
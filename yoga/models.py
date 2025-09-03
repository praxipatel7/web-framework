from django.db import models

# Create your models here.
class YogaPose(models.Model):
    name = models.CharField(max_length=255)
    sanskrit_name = models.CharField(max_length=255)
    description = models.TextField()
    benifits = models.TextField()
    level = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class YogaClass(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    duration = models.IntegerField()
    level = models.CharField(max_length=255)
    teacher = models.CharField(max_length=255)


    def __str__(self):
        return self.title


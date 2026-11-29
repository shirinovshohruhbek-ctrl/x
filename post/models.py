from django.db import models


class Video(models.Model):
    matn = models.CharField(max_length=100)
    video = models.FileField(upload_to='videos/', null=True, blank=True)


class Photos(models.Model):
    matn = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='photos/', null=True, blank=True)


class Audios(models.Model):
    matn = models.CharField(max_length=80)
    audio = models.FileField(upload_to='audios/', null=True, blank=True)
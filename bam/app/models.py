from django.db import models

from django.contrib.auth.models import User
from django.contrib.contenttypes.models import ContentType

class Company(models.Model):
    user = models.ForeignKey(User, verbose_name=u'Пользователь',on_delete=models.CASCADE )
    info = models.CharField(max_length=300, verbose_name=u'Информация о компании', blank=True)
    title = models.CharField(max_length=100, verbose_name=u'Название компании')
    url = models.CharField(max_length=100, verbose_name=u'Ссылка на сайт')
    location = models.CharField(max_length=140, verbose_name=u'Город')
    def __unicode__(self):
        return u'%s' % self.title

class CompanyImage(models.Model):
    description = models.CharField(max_length=200, verbose_name=u'Описание')
    file_up = models.FileField(upload_to='images/company',blank=True, verbose_name=u'Фотографии')
    order = models.ForeignKey(Company, verbose_name=u'Фото компании',on_delete=models.CASCADE )
    class Meta:
        verbose_name = u'Фото компании'
        verbose_name_plural = u'Фото'
    def __unicode__(self):
        return u'%s' % self.id
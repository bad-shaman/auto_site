from django.db import models

# Create your models here.
class Company(models.Model):
    user = models.CharField( max_length=300,verbose_name=u'Пользователь')
    info = models.CharField(max_length=300, verbose_name=u'Информация о компании', blank=True)
class CompanyImage(models.Model):
    description = models.CharField(max_length=200, verbose_name=u'Описание', default='')
    file = models.FileField(upload_to='images/company',blank=True, verbose_name=u'Фотографии')
    order = models.ForeignKey(Company, verbose_name=u'Фото компании')

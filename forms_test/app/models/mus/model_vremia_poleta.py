# Create your models here.
from django.db import models
from datetime import date
from django.shortcuts import reverse
from app.id_funkzia import gen_id
from app.models.model_polet_class import Marshrut_model


# по сведениям о маршруте
class Model_vremia_vzleta_class(models.Model):
    marshrut = models.OneToOneField(Marshrut_model, on_delete=models.CASCADE)
    renewal_date = models.DateField(default=date.today(), verbose_name="Дата взлета")
    vremia_nazala = models.TimeField(verbose_name="Время взлета")
    vremia_vzleta_is_save = models.NullBooleanField(blank=True)
    def get_absolute_url(self):
        return reverse('detail_vremia_vzleta', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_absolute_url_1(self):
        return reverse('delete_vremia_vzleta', kwargs={'pk': self.id})

        # функкция для отображения изменения в шаблоне 'polet_list.html' для этой модели

    def get_absolute_url_2(self):
        return reverse('update_vremia_vzleta', kwargs={'pk': self.id})



    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, Model_vremia_vzleta_class)
            print(gen_id(nomer, Model_vremia_vzleta_class), "Результат функции")
        self.vremia_vzleta_is_save = True
        super().save(*args, **kwargs)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        managed = True
        db_table = 'Взлет'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Взлет инфа'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о взлете'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']

    def __str__(self):
        return "%s" % self.marshrut


class Model_vremia_posadki_class(models.Model):
    marshrut = models.ForeignKey(Marshrut_model, on_delete=models.CASCADE)
    renewal_date = models.DateField(default=date.today(), verbose_name="Дата посадка")
    vremia_nazala = models.TimeField(verbose_name="Время посадка")
    vremia_posadki_is_save = models.NullBooleanField(blank=True)
    # функция записи данных моделив две разные базы данных
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, Model_vremia_posadki_class)
        self.vremia_posadki_is_save = True
        super().save(*args, **kwargs)


    class Meta:
        # параметр для изменения параметров  базы
        # данных
        managed = True
        db_table = 'посадка'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус сведения о посадке'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о посадке'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']

    def __str__(self):
        return "%s" % self.marshrut

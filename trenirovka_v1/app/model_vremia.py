# Create your models here.
from django.db import models
from datetime import date

from app.id_funkzia import gen_id
from app.model_marshrut import model_marshrut_class

ap = (
    ('прибытие', 'пункт_прибытия'),
    ('убытие', 'пункт_убытия'),
    ('3 OAO', '3 OAO')
   )
# по сведениям о маршруте
class model_vremia_viezda_class(models.Model):
    poezdka = models.ForeignKey(model_marshrut_class, on_delete=models.CASCADE)
    date_viezda = models.DateField(default=date.today(), verbose_name="Дата выезда(прибытия)")
    vremia_viezda = models.TimeField(verbose_name="Время выезда(прибытия)")
    element = models.CharField(max_length=60, verbose_name="Элемент движения",
                                  choices=ap)
    # функция записи данных моделив две разные базы данных
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 20830
            self.id = gen_id(nomer, model_vremia_viezda_class)

        print('ID ^^^^', self.id)
        super().save(*args, **kwargs)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        managed = True
        db_table = 'Время элементов движения'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Время движения'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о времени движения в точках'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']

    def __str__(self):
        return " %s  %s" % (self.poezdka, self.element)

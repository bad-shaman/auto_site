# Create your models here.
from django.db import models

from app.model_poezdka import poezdka

from app.id_funkzia import gen_id




# по сведениям о маршруте
class model_marshrut_class(models.Model):
    viezd = models.ForeignKey(poezdka, on_delete=models.CASCADE)
    punkt_1 = models.CharField(max_length=100, blank=True, verbose_name="Пункты поездки")



    # функция записи данных моделив две разные базы данных
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 20830
            self.id = gen_id(nomer,model_marshrut_class)
            print(gen_id(nomer,model_marshrut_class), "?????")

        super().save(*args, **kwargs)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        #managed = True

        db_table = 'Маршрут'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус маршрута'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о маршруте'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']


    def __str__(self):
        #
        return "Пункт маршрута %s %s %s" % (self.punkt_1,self.viezd.renewal_date, self.viezd.reg_nomer)


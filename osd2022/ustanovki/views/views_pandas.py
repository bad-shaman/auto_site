# библиотека для работы с ексель
import openpyxl
from django.views.generic import TemplateView
import pandas
import matplotlib.pyplot as plt
import matplotlib
# import xlsxwriter
# # библиотека для работы с ексель
# import openpyxl
# ипортируем модули для работы с возможностями операционной
# системы а именно нужно получить путь к файлу
from os.path import join, abspath

from ustanovki.model.model_av_podrazdelen import Av_Podrazdelenie_Model


class Panda_Data(TemplateView):
    # шаблон отображения данных
    template_name = 'av_podrazdelen/list_pandas.html'
    # вызываем функциию и добавляем в нее свои данные
    def get_context_data(self, **kwargs):
        # объект/context/ наследуеи свойства родителя
        context = super(Panda_Data, self).get_context_data(**kwargs)
        # получаем данные из бд
        av=Av_Podrazdelenie_Model.objects.all()
        # создаем сисок для складирования данных
        spisok=[[],[],[],]
        # складируем данные по отдельности
        for iter_1 in av:
            spisok[0].append(iter_1.av_podrazd)
            spisok[1].append(iter_1.zaplanirovano_toplivo)
            spisok[2].append(iter_1.razchod_topliva)

        context['pandas']=spisok[0]
        context["toplivo"]=spisok[1]

        # делаем из списка датафрейм пандас
        df = pandas.DataFrame(spisok)
        df.to_excel('mi_8.xlsx')
        # print('*********', df)
        # считываем данные из еесель файла указываем путь и лист, header=None,index=False)
        fd=pandas.read_excel('ros.xlsx', sheet_name='Shet', header=None)
        # print(fd.sum(), "Cумма по столбцам")
        # print(df.mean(),"cреднее по столбцам")
        # print(fd.value_counts(), "Количество повторяющихся значений")
        # nn=fd.value_counts()
        # nn=fd.describe() вся статистика
        # nn=fd.median()
        # print(nn, "Медиана")
        #
        # nn1 = fd.mean()
        # print("cреднее значение",nn1)
        # nn2=fd.value_counts()
        # print("%%%%%",nn2)
        n1=fd.agg(['sum','mean','std','max'])
        # n1=fd.agg(['sum'],)
        print(n1)
        # for it in n1:
        #     print(it)
            # print(it,'cумма', 'среднее значение','стандартное отклонение')
        fd.plot(kind='bar')

        return context


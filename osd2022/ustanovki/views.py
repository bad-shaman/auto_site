# импортируем модуль
import matplotlib.pyplot as plt
# создаем список с данными
# squares=[[100,110],[200,80],[60,160]]
# pзначение у
squares=[100,110,200,80,60,160]
# значение х
input_data=[4,2,6,8,10,12]
# помещаем данные в модуль для обрабоки данных
# linewidth=5 - толщина
plt.plot(input_data,squares, linewidth=5)
# название графика
plt.title("КРИВАЯ ХЗ", fontsize=24)
# подписи осей
plt.xlabel("Часы", fontsize=14)
plt.ylabel("Тонны", fontsize=14)
# Назначение размера шрифта делений на осях.
plt.tick_params(axis="both",which="major",labelsize=14)
# координаты точек
x=[4,6,8]
y=[120,140,180]

# вывод точек и толщины и цвет
plt.scatter(x,y,c='red', edgecolors='none',s=100)
# выводим граифк
# plt.show()
# заись в файл
plt.savefig('squares_plot.png', bbox_inches='tight')


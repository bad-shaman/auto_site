
import os

import platform
import pyproj
# import pyproj
from pathlib import Path
import ustanovki

# указываем путь к файлам географии

world_shp = Path(ustanovki.__file__).resolve().parent / 'data_graniz' / 'TM_WORLD_BORDERS-0.3.shp'
ss=[2,4,5]
print(pyproj.__version__,dir(ss))
print("@@@",ss.count(2))
# Build paths inside the project like this: os.path.join(BASE_DIR, ...)



BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# секретный ключ, представляющий собой строку с произвольным
# набором символов. Активно используется программным ядром Django и подсистемой
# разграничения доступа для шифрования важных данных.
SECRET_KEY = 'a6-=q=tn=)$zjm6(!847oq_gx$tzef9b2fwdl_j1gpva3utm!+'

# режим отладки включен в боевом режиме отключать
DEBUG = True

# список доверенных хостов
ALLOWED_HOSTS = []


# Список приложений, зарегистрированных в проекте, задается параметром
INSTALLED_APPS = [
    'django.contrib.admin', # модуль административной панели
    'django.contrib.auth', # модуль аутонтификации (активные пользователи)
    # реализует работу встроенной во фреймворк подсистемы
    # разграничения доступа. Используется административным сайтом (приложением
    # django. contrib. admin);

    'django.contrib.contenttypes',# хранит список всех моделей, объявленных во
# всех приложениях сайта. Используется при создании полиморфных связей между
# моделями (см. главу 16), административным сайтом, подсистемой разграничения
# доступа (приложениями django.contrib.admin и django.contrib.auth);

    'django.contrib.sessions', # модуль для работы с сессиями
    'django.contrib.messages', # модуль вывода сообщений
    'django.contrib.staticfiles',#dj ango. contrib. staticfiles - реализует обработку статических файлов (см. гла-
    # ву 11). Необходимо, если в составе сайта имеются статические файлы.

    'django.contrib.gis',
    'ustanovki.apps.UstanovkiConfig',# название самого приложение и путь его настройкам
    # 'djgeojson',
    # 'jsonfield',
    # 'widget_tweaks',
]

# Посредник (middleware) Django- это программный модуль, выполняющий предварительную
# обработку клиентского запроса перед передачей его контроллеру, а
# также окончательную обработку ответа, сгенерированного контроллером. Список
# посредников, зарегистрированных в проекте, указывается в параметре MIDDLEWARE.
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',# защиту сайта от сетевых атак;
    'django.contrib.sessions.middleware.SessionMiddleware',# django.contrib.sessions.rniddleware.SessionMiddleware - обеспечивает работу
# сессий на низком уровне. Используется подсистемами разграничения доступа,
# сессий и всплывающих сообщений
    'django.middleware.locale.LocaleMiddleware',# обязательный модуль для русификации админки

    'django.middleware.common.CommonMiddleware',# dj ango .rniddleware. cornrnon. CommonМiddleware - участвует в предварительной обработке
# запросов;

    'django.middleware.csrf.CsrfViewMiddleware',# django.rniddleware. csrf .CsrfViewMiddleware - осуществляет защиту от межсайтовых
# запросов при обработке данных, переданных сайту НТТР-методом POST;

    'django.contrib.auth.middleware.AuthenticationMiddleware',# django.contrib. auth.rniddleware.AuthenticationMiddleware - добавляет в объект
# запроса атрибут, хранящий текущего пользователя. Через этот атрибут в контроллерах
# и шаблонах можно выяснить, какой пользователь выполнил вход на
# сайт и выполнил ли вообще. Используется административным сайтом и подсистемой
# разграничения доступа (приложениями django.contrib.adrnin и django.
# contrib. auth);

    'django.contrib.messages.middleware.MessageMiddleware',# dj ango. contrib .rnessages .rniddleware. MessageMiddleware - обеспечивает обработку
# всплывающих сообщений на низком уровне.
    'django.middleware.clickjacking.XFrameOptionsMiddleware',# dj ango .middleware. clickjacking. XFrameOptionsMiddleware - реализует дополнительную
# защиту сайта от сетевых атак.
]

ROOT_URLCONF = 'osd2022.urls'# путь к файлу /urls/ где прописаны маршруты вызовов

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # 'DIRS': [os.path.join(BASE_DIR, 'templates')]

        # 'DIRS1': ['path/to/installed/django_admin_geomap/templates'],
        'DIRS': [os.path.join(BASE_DIR, 'ustanovki/templates')]     # указываем путь к шаблонам
        ,
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'osd2022.wsgi.application'


# Database
# https://docs.djangoproject.com/en/2.2/ref/settings/#databases

DATABASES = {
# default- Это конфигурация подключения к базе данных
# по умолчанию. У вас всегда должен быть набор настроек по умолчанию.

    'default': {

# ENGINE- формат используемой базы данных. Указывается как путь к модулю,
# Доступны
# • django.dЬ.backends.sqliteЗ- SQLite;
# • django.dЬ.backends.mysql-MySQL;
# • django.dЬ.backends .postgresql - PostgreSQL;
# • dj ango. dЬ. backends. oracle - Oracle
        # 'ENGINE': 'django.db.backends.postgresql_psycopg2'- Это указывает Django использовать серверную часть
        # Postgres. Это, в свою очередь, использует psycopg2
        # библиотеку Python Postgres,
        # ;

        'ENGINE': 'django.contrib.gis.db.backends.postgis',
        # 'ENGINE': 'django.db.backends.postgresql',
        # 'ENGINE': 'django.contrib.gis.db.backends.postgis'
        # NАМЕ - Имя базы данных, если используется SQLite, или имя базы данных
        # в случае серверных СУБД имя базы данных;
        'NAME': 'osd44',
        # USER - имя пользователя, от имени которого Django подключается к базе данных;
        'USER': 'postgres',
        # PASSWORD - пароль пользователя, от имени которого Django подключается
        # к базе;
        'PASSWORD': '1234',
        # ноsт - интернет-адрес компьютера, на котором работает СУБД;
        'HOST': 'localhost',
        # PORT - номер ТСР-порта, через который выполняется подключение к СУБД.
        # Значение по умолчанию - пустая строка (используется порт по умолчанию);
        'PORT': '5432',
        "autocommit": True
    },'db1': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db_1.sqlite3'),
    },
}


# Password validation
# https://docs.djangoproject.com/en/2.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/2.2/topics/i18n/

LANGUAGE_CODE = 'ru-ru'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_L10N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/2.2/howto/static-files/

STATIC_URL = '/static/'

LOGIN_URL = 'login'
# адрес, куда нужно перенаправлять пользователя для входа
# в систему, например из обработчиков с декоратором login_required;

LOGOUT_URL = 'logout'
# адрес, перейдя по которому, пользователь выйдет из своего
# # аккаунта.
da22=os.name
# проверка типа платформы
dd33=platform.architecture()[0]
if da22=='nt':
    OSGEO4W = r"C:\OSGeo4W"
    # if '64' in platform.architecture()[0]:
        # OSGEO4W += "64"
    assert os.path.isdir(OSGEO4W), "Directory does not exist: " + OSGEO4W
    os.environ['OSGEO4W_ROOT'] = OSGEO4W
    os.environ['GDAL_DATA'] = OSGEO4W + r"\share\gdal"
    os.environ['PROJ_LIB'] = OSGEO4W + r"\share\proj"
    os.environ['PATH'] = OSGEO4W + r"\bin;" + os.environ['PATH']
    GDAL_LIBRARY_PATH = r'C:\OSGeo4W\bin\gdal304.dll'
#

# Блок считывания шерп файла и парсинг его
from django.contrib.gis.gdal import DataSource
# from geodjango.settings import world_shp
ds=DataSource(world_shp)
lyo=ds[0]
ss=lyo.fields
print(ss,"Проверка",lyo)
print(ss[7], "************")
for data in lyo:
    if data.get('NAME')=='Russia':
        print("Значение",data.get('NAME'))
        print(data.geom.num_points, 'Хрень')
        print(len(data), "Количество элементов")

UTM_X = 565718.523517
UTM_Y = 3980998.9244
srcProj = pyproj.Proj(proj="utm", zone="17",
ellps="clrk66", units="m")
dstProj = pyproj.Proj(proj='longlat', ellps ='WGS84',datum='WGS84')
long ,lat = pyproj.transform(srcProj, dstProj, UTM_X, UTM_Y)
# print ("Координата 17-й зоны UTM " +
# "({:.4f},{:.4f}) ".format(UTM_X, UTM_Y) +
# "=(:.4f),{:.4f}".format(long, lat))
print(lat,"координата", long)

angle = 315 # 315 градусов = северо-восток,
distance = 10000
geod = pyproj.Geod(ellps='clrk66')
long2 ,lat2, invAngle = geod.fwd(long, lat ,angle, distance)
print(lat2,"ещё",long2,"****",invAngle) #координаты и азимут

# if os.name == 'nt':
# import platform
# OSGEO4W = r"C:\OSGeo4W"
#     # if '64' in platform.architecture()[0]:
# # OSGEO4W += "64"
# assert os.path.isdir(OSGEO4W), "Directory does not exist: " + OSGEO4W
# os.environ['OSGEO4W_ROOT'] = OSGEO4W
# os.environ['GDAL_DATA'] = OSGEO4W + r"\share\gdal"
# os.environ['PROJ_LIB'] = OSGEO4W + r"\share\proj"
# os.environ['PATH'] = OSGEO4W + r"\bin;" + os.environ['PATH']
# GDAL_LIBRARY_PATH = r'C:\OSGeo4W\bin\gdal304.dll'


# import os
# if os.name == 'nt':
#     import platform
#     OSGEO4W = r"C:\OSGeo4W"
#     if '64' in platform.architecture()[0]:
#         OSGEO4W += "64"
#     assert os.path.isdir(OSGEO4W), "Directory does not exist: " + OSGEO4W
#     os.environ['OSGEO4W_ROOT'] = OSGEO4W
#     os.environ['GDAL_DATA'] = OSGEO4W + r"\share\gdal"
#     os.environ['PROJ_LIB'] = OSGEO4W + r"\share\proj"
#     os.environ['PATH'] = OSGEO4W + r"\bin;" + os.environ['PATH']
#     GDAL_LIBRARY_PATH = r'C:\OSGeo4W64\bin\gdal300.dll

import os
from pathlib import Path

# задает путь к папке проекта в данном случае текущая папака
BASE_DIR = Path(__file__).resolve().parent.parent

# секретный ключ, представляющий собой строку с произвольным
# набором символов. Активно используется программным ядром Django и подсистемой
# разграничения доступа для шифрования важных данных.
SECRET_KEY = 'g%%xx9qe=mj*0*9%6fy34gnm1e%ka)6y11-%(nykzjc_^1jp=c'



# в данном случае включен режим отладки, (б боевом режиме нет)ошибки будут выводиться на странице
DEBUG = True

ALLOWED_HOSTS = []


# Application definition
# Список приложений, зарегистрированных в проекте, задается параметром
# INSTALLED APPS.
INSTALLED_APPS = [
    # название самого приложение и путь его настройкам
    'app.apps.AppConfig1',
    # модуль административной панели
    'django.contrib.admin',
    # модуль аутонтификации (активные пользователи)
    # реализует работу встроенной во фреймворк подсистемы
    # разграничения доступа. Используется административным сайтом (приложением
    # django. contrib. admin);
    'django.contrib.auth',
    # модуль раграничение доступа взависимости от прав
# хранит список всех моделей, объявленных во
# всех приложениях сайта. Используется при создании полиморфных связей между
# моделями (см. главу 16), административным сайтом, подсистемой разграничения
# доступа (приложениями django.contrib.admin и django.contrib.auth);
    'django.contrib.contenttypes',
    # модуль для работы с сессиями
    'django.contrib.sessions',
    # модуль вывода сообщений
    'django.contrib.messages',
    #dj ango. contrib. staticfiles - реализует обработку статических файлов (см. гла-
    # ву 11). Необходимо, если в составе сайта имеются статические файлы.
    'django.contrib.staticfiles',
    # 'widget_tweaks',

]
# Посредник (middleware) Django- это программный модуль, выполняющий предварительную
# обработку клиентского запроса перед передачей его контроллеру, а
# также окончательную обработку ответа, сгенерированного контроллером. Список
# посредников, зарегистрированных в проекте, указывается в параметре MIDDLEWARE.
MIDDLEWARE = [
# django.rniddleware.security.SecurityMiddleware
# защиту сайта от сетевых атак;
    'django.middleware.security.SecurityMiddleware',
# django.contrib.sessions.rniddleware.SessionMiddleware - обеспечивает работу
# сессий на низком уровне. Используется подсистемами разграничения доступа,
# сессий и всплывающих сообщений
    'django.contrib.sessions.middleware.SessionMiddleware',
# обязательный модуль для русификации админки
    'django.middleware.locale.LocaleMiddleware',
# dj ango .rniddleware. cornrnon. CommonМiddleware - участвует в предварительной обработке
# запросов;
    'django.middleware.common.CommonMiddleware',
# django.rniddleware. csrf .CsrfViewMiddleware - осуществляет защиту от межсайтовых
# запросов при обработке данных, переданных сайту НТТР-методом POST;
    'django.middleware.csrf.CsrfViewMiddleware',
# django.contrib. auth.rniddleware.AuthenticationMiddleware - добавляет в объект
# запроса атрибут, хранящий текущего пользователя. Через этот атрибут в контроллерах
# и шаблонах можно выяснить, какой пользователь выполнил вход на
# сайт и выполнил ли вообще. Используется административным сайтом и подсистемой
# разграничения доступа (приложениями django.contrib.adrnin и django.
# contrib. auth);
    'django.contrib.auth.middleware.AuthenticationMiddleware',
# dj ango. contrib .rnessages .rniddleware. MessageMiddleware - обеспечивает обработку
# всплывающих сообщений на низком уровне.
    'django.contrib.messages.middleware.MessageMiddleware',
# dj ango .middleware. clickjacking. XFrameOptionsMiddleware - реализует дополнительную
# защиту сайта от сетевых атак.
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# путь к файлу /urls/ где прописаны маршруты вызовов
ROOT_URLCONF = 'osd2021.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'app/templates')]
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

WSGI_APPLICATION = 'osd2021.wsgi.application'


# Database
# https://docs.djangoproject.com/en/3.1/ref/settings/#databases

DATABASES = {
    'default': {

# ENGINE- формат используемой базы данных. Указывается как путь к модулю,
# Доступны
# • django.dЬ.backends.sqliteЗ- SQLite;
# • django.dЬ.backends.mysql-MySQL;
# • django.dЬ.backends .postgresql - PostgreSQL;
# • dj ango. dЬ. backends. oracle - Oracle;

        'ENGINE': 'django.db.backends.postgresql',
        # NАМЕ - пуrъ к файлу базы данных, если используется SQLite, или имя базы данных
        # в случае серверных СУБД;
        'NAME': 'bam',
        # USER - имя пользователя, от имени которого Django подключается к базе данных;
        'USER': 'shaman',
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
    'db2': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db_2.sqlite3'),
    },
    'db3': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db_3.sqlite3'),
    }

}



# Password validation
# https://docs.djangoproject.com/en/3.1/ref/settings/#auth-password-validators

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
# https://docs.djangoproject.com/en/3.1/topics/i18n/

LANGUAGE_CODE = 'ru-ru'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_L10N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/3.1/howto/static-files/

STATIC_URL = '/static/'

LOGIN_REDIRECT_URL = 'dashboard'
# LOGIN_REDIRECT_URL – указывает адрес, куда Django будет перенаправлять
# пользователя при успешной авторизации, если не указан GET-параметр
# next;

LOGIN_URL = 'login'
# адрес, куда нужно перенаправлять пользователя для входа
# в систему, например из обработчиков с декоратором login_required;

LOGOUT_URL = 'logout'
# адрес, перейдя по которому, пользователь выйдет из своего
# # аккаунта.

MEDIA_URL = '/media/'
# это базовый URL, от которого будут формироваться адреса файлов.

MEDIA_ROOT = os.path.join(BASE_DIR, 'media/')
# путь в файловой системе, где эти файлы будут храниться. Мы
# не задаем этот путь явно, а используем BASE_DIR, чтобы наш код был универ-
# сальным.


ALLOWED_HOSTS = ['localhost', '127.0.0.1']
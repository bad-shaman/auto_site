
import os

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
    'ustanovki.apps.UstanovkiConfig',# название самого приложение и путь его настройкам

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
    ''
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
    'default': {

# ENGINE- формат используемой базы данных. Указывается как путь к модулю,
# Доступны
# • django.dЬ.backends.sqliteЗ- SQLite;
# • django.dЬ.backends.mysql-MySQL;
# • django.dЬ.backends .postgresql - PostgreSQL;
# • dj ango. dЬ. backends. oracle - Oracle;

        'ENGINE': 'django.db.backends.postgresql',
        # NАМЕ - пуrъ к файлу базы данных, если используется SQLite, или имя базы данных
        # в случае серверных СУБД имя базы данных;
        'NAME': 'osd2022',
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
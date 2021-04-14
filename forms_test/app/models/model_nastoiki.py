from datetime import date  # моуль для работы  c датой

from django.db import models
from django.shortcuts import reverse  # модуль реверс , по условному имени возвращает url адрес

from app.models.model_polet_class import Polet_perevozka_model
from app.settings_proekt.organ_nomer import ap, organ  # словарь соответствия номера и знапче



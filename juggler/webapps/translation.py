from modeltranslation.translator import TranslationOptions
from modeltranslation.translator import translator

from .models import Webapp


class WebappTranslationOptions(TranslationOptions):
    fields = ["description"]


translator.register(Webapp, WebappTranslationOptions)

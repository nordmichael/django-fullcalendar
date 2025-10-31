from modeltranslation.translator import translator, TranslationOptions
from .models import CalendarEvent

class CalendarEventTranslationOptions(TranslationOptions):
    fields = ('title',)

translator.register(CalendarEvent, CalendarEventTranslationOptions)

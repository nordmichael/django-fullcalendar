from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import CalendarEvent

class CalendarEventAdmin(TranslationAdmin):
    pass

admin.site.register(CalendarEvent, CalendarEventAdmin)

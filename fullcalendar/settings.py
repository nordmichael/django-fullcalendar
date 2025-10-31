from django.core.exceptions import ImproperlyConfigured
from django.conf import settings

# A list of all the settings that can be customized
DEFAULT_SETTINGS = {
    'css_url': 'https://cdnjs.cloudflare.com/ajax/libs/fullcalendar/6.1.19/main.min.css',
    'print_css_url': None,
    'javascript_url': 'https://cdnjs.cloudflare.com/ajax/libs/fullcalendar/6.1.19/index.global.min.js',
    'jquery_url': 'https://cdnjs.cloudflare.com/ajax/libs/jquery/3.7.1/jquery.min.js',
    'jquery_ui_url': 'https://cdnjs.cloudflare.com/ajax/libs/jqueryui/1.14.1/jquery-ui.min.js',
}

# A dictionary of the user's custom settings
USER_SETTINGS = getattr(settings, 'FULLCALENDAR', {})

# A dictionary of the final settings
SETTINGS = {**DEFAULT_SETTINGS, **USER_SETTINGS}

def get_setting(name):
    """
    Returns the value of a setting.
    """
    if name not in SETTINGS:
        raise ImproperlyConfigured(f'The setting "{name}" is not defined.')
    return SETTINGS[name]

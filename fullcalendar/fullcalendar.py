from .settings import get_setting

def css_url():
    return get_setting('css_url')

def print_css_url():
    return get_setting('print_css_url')

def javascript_url():
    return get_setting('javascript_url')

def jquery_url():
    return get_setting('jquery_url')

def jquery_ui_url():
    return get_setting('jquery_ui_url')

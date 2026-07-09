from django import template

register = template.Library()

@register.filter
def get_item(dictionary, key):
    """Get item from dictionary by key"""
    if isinstance(dictionary, dict):
        return dictionary.get(key, '')
    return ''

@register.filter
def lookup(value, key):
    """Get value from dictionary using key"""
    if isinstance(value, dict):
        return value.get(key)
    return None

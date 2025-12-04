from django import template
register = template.Library()

@register.filter
def get_text(profile, key):
    """
    Obtains an arbitrary profile text from a template

    Usage: {{ profile|get_text:"TAGLINE" }}

    Args:
        profile (Profile): The profile object
        key (str): The key identifying the profile text entry.

        Returns:
            str: The requested text or an empty string if it doesn't exist.
    """
    return profile.get_text(key) if profile else ''
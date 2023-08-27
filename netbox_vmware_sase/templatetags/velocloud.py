from django import template  # pylint: disable=import-error

register = template.Library()  # pylint: disable=invalid-name


@register.filter(is_safe=True)
def velocloud_status_color(value: str):
    local_colors = {"CONNECTED": "success", "OFFLINE": "danger", "NEVER_ACTIVATED": "blue"}
    return local_colors.get(value, "default")

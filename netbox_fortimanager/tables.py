import django_tables2 as tables
from netbox.tables import NetBoxTable, columns
from .models import FortimanagerDevice

DEVICE_MATCH_LINK = """
{% if record.devicematch == "Device exists" %}
    <a href ="{{ record.deviceurl }}">
{% endif %}
    <span class="badge bg-{% if record.devicematch == "No matching serial" %}danger{% endif %}{% if record.devicematch == "Device exists" %}success{% endif %}">{{ record.devicematch }}
{% if record.devicematch == "Device exists" %}
    </a>
{% endif %}
"""

class FortimanagerDeviceTable(NetBoxTable):
    devicematch = tables.TemplateColumn(template_code=DEVICE_MATCH_LINK)

    class Meta(NetBoxTable.Meta):
        model = FortimanagerDevice
        fields = ('name', 'desc',  'device_type', 'serial', 'realver', 'os_ver', 'mr', 'patch', 'devicematch')
        default_columns = ('name', 'device_type', 'serial', 'realver', 'devicematch')

import django_tables2 as tables
from netbox.tables import BaseTable

DEVICE_MATCH_LINK = """
{% if record.devicematch == "Device exists" %}
    <a href ="{{ record.deviceurl }}">
{% endif %}
    <span class="badge bg-{% if record.devicematch == "No matching serial" %}danger{% endif %}{% if record.devicematch == "Device exists" %}success{% endif %}">{{ record.devicematch }}</span>
{% if record.devicematch == "Device exists" %}
    </a>
{% endif %}
"""


class FortiManagerDeviceTable(BaseTable):
    name = tables.Column()
    desc = tables.Column()
    device_type = tables.Column()
    serial = tables.Column()
    realver = tables.Column()
    os_ver = tables.Column()
    mr = tables.Column()
    patch = tables.Column()
    devicematch = tables.TemplateColumn(template_code=DEVICE_MATCH_LINK)

    class Meta(BaseTable.Meta):
        empty_text = "No FortiManager devices found."
        fields = (
            'name',
            'desc',
            'device_type',
            'serial',
            'realver',
            'os_ver',
            'mr',
            'patch',
            'devicematch',
        )
        default_columns = ('name', 'device_type', 'serial', 'realver', 'devicematch')

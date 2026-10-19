from django.conf import settings
from django.shortcuts import get_object_or_404, render
from django.utils.translation import gettext as _
from netbox.views import generic
from tenancy.models import Tenant
from utilities.views import ViewTab, register_model_view

from . import fortimanager, tables


class FMGListViewTab(ViewTab):
    def render(self, instance):
        return super().render(instance)


@register_model_view(Tenant, "Fortimanager")
class FortiManagerDeviceListView(generic.ObjectListView):
    queryset = Tenant.objects.none()
    tab = FMGListViewTab(label=_("Fortimanager"), permission="dcim.read_device", weight=5000)

    def get(self, request, pk, *args, **kwargs):
        tenant = get_object_or_404(Tenant, pk=pk)
        tenant.get_custom_fields()
        adom = tenant.cf.get("Fortimanager_ADOM")

        devices = []
        error = ""
        if not adom:
            error = _("No FortiManager ADOM is configured for this tenant.")
        else:
            plugin_settings = settings.PLUGINS_CONFIG.get("netbox_fortimanager", {})
            required_settings = ("fortimanager_host", "fortimanager_user", "fortimanager_pass")
            if not all(plugin_settings.get(key) for key in required_settings):
                error = _("FortiManager plugin settings are incomplete.")
            else:
                result = fortimanager.get_data(
                    adom,
                    plugin_settings["fortimanager_host"],
                    plugin_settings["fortimanager_user"],
                    plugin_settings["fortimanager_pass"],
                )
                devices = result.devices
                error = result.error

        search_query = request.GET.get("q", "").strip()
        if search_query:
            search_term = search_query.casefold()
            searchable_fields = ("name", "serial", "device_type")
            devices = [
                device
                for device in devices
                if any(
                    search_term in (getattr(device, field, "") or "").casefold()
                    for field in searchable_fields
                )
            ]

        table = tables.FortiManagerDeviceTable(devices)
        table.configure(request)
        context = {
            "table": table,
            "tenant": tenant,
            "err": error,
        }
        if search_query:
            return render(request, "fortimanager_table.html", context)
        return render(request, "fmgdevicelist.html", context)

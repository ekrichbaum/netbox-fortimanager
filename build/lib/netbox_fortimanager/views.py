from netbox.views import generic
from . import forms, models, tables
from tenancy.models import Tenant
from utilities.views import ViewTab, register_model_view
from django.utils.translation import gettext as _
from django.conf import settings
from django.shortcuts import get_object_or_404, redirect, render, reverse
from . import fortimanager

from django_tables2.config import RequestConfig
from django_tables2.export.export import TableExport

PLUGIN_SETTINGS = settings.PLUGINS_CONFIG.get("nextbox_fortimanager", dict())

### FortimanagerDevice
#class FortimanagerDeviceView(generic.ObjectView):
#    queryset = models.FortimanagerDevice.objects.none()

class TenantFortimanagerDeviceListView(generic.ObjectListView):
#    queryset = models.FortimanagerDevice.objects.none()
    table = tables.FortimanagerDeviceTable
#    filterset = filtersets.FortimanagerDeviceFilterSet
#    filterset_form = forms.FortimanagerDeviceFilterForm
    action_buttons = ('export', )

class FMGListViewTab(ViewTab):
    def render(self, instance):
        return super().render(instance)

@register_model_view(Tenant, "Fortimanager")
class TenantFortimanagerDeviceListView(generic.ObjectListView):
    queryset = models.FortimanagerDevice.objects.none()
    template_name = "fmgdevicelist.html"
    tab = FMGListViewTab( label=_("Fortimanager"), permission="dcim.read_device", weight=5000 )

    def get(self, request, pk, *args, **kwargs):
        """Get request."""
        # pk is accurate.
        # All tenants? .count works but results does not..
        m = Tenant.objects.filter(id=pk)
#        for item in m:
#            tempT = item
#        tempT.get_custom_fields()
        m[0].get_custom_fields()
        adom = m[0].cf["Fortimanager_ADOM"]

        extra_context = { }
        extra_context["err"] = ""
        extra_context["fmgdata"] = [{}]
        if not(adom in (None, '')):
            try:
                extra_context["fmgdata"] = fortimanager.get_data(
                    adom,
                    settings.PLUGINS_CONFIG["netbox_fortimanager"]["fortimanager_host"],
                    settings.PLUGINS_CONFIG["netbox_fortimanager"]["fortimanager_user"],
                    settings.PLUGINS_CONFIG["netbox_fortimanager"]["fortimanager_pass"],
                )
            except Exception as err:  # pylint: disable=broad-except
                # Be very defensive so that broken Fortimanager doesn't break Netbox.
                extra_context["err"]=err
                pass
        table = tables.FortimanagerDeviceTable(extra_context["fmgdata"].devices)
#        RequestConfig(request, paginate={"per_page": 25}).configure(table)

        RequestConfig(request).configure(table)

        export_format = request.GET.get("_export", None)
#        if TableExport.is_valid_format(export_format):
#            exporter = TableExport(export_format, table)
#            return exporter.response(f"table.{export_format})

        return render(
            request, "fmgdevicelist.html", {"table": table}
        )

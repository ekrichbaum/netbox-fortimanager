from copy import deepcopy
from netbox.views import generic
from netbox.tables import NetBoxTable, columns
from tenancy.models import Tenant
from . import forms, models, tables, filtersets
from . import fortimanager
from utilities.views import ViewTab, register_model_view
#from utilities.htmx import is_embedded, is_htmx
from django.utils.translation import gettext as _
from django.conf import settings
from django.shortcuts import get_object_or_404, redirect, render, reverse
from django.contrib.contenttypes.models import ContentType
from django_tables2.config import RequestConfig

PLUGIN_SETTINGS = settings.PLUGINS_CONFIG.get("nextbox_fortimanager", dict())

### NetboxFortimanagerConfig
#class NetboxFortimanagerConfigView(generic.ObjectView):
#    queryset = models.NetboxFortimanagerConfig.objects.none()

#class NetboxFortimanagerConfigListView(generic.ObjectListView):
#    queryset = models.NetboxFortimanagerConfig.objects.none()
#    table = tables.NetboxFortimanagerConfigTable
#    filterset = filtersets.NetboxFortimanagerConfigFilterSet
#    filterset_form = forms.NetboxFortimanagerConfigFilterForm
#    actions = ('export', )

class FMGListViewTab(ViewTab):
    def render(self, instance):
        return super().render(instance)

@register_model_view(Tenant, "Fortimanager")
class NetboxFortimanagerConfigListView(generic.ObjectListView):
    queryset = models.NetboxFortimanagerConfig.objects.none()
#    template_name = "fmgdevicelist.html"
    tab = FMGListViewTab( label=_("Fortimanager"), permission="dcim.read_device", weight=5000 )

    def get_extra_context(self, request, instance):
        # Compile context data
        context_data = instance.get_config_context()
        context_data.update({'tenant': instance})

        return {
            'context_data': context_data,
        }

    def get(self, request, pk, *args, **kwargs):
        """Get request."""
#        model = self.queryset.model
        model = models.NetboxFortimanagerConfig
        content_type = ContentType.objects.get_for_model(model)

        # Determine the available actions
        actions = self.get_permitted_actions(request.user)

        # pk is accurate.
        # All tenants? .count works but results does not..
        m = Tenant.objects.filter(id=pk)
        m[0].get_custom_fields()
        adom = m[0].cf["Fortimanager_ADOM"]

        err = ""
        fmgdata = [{}]
        if not(adom in (None, '')):
            try:
                fmgdata = fortimanager.get_data(
                    adom,
                    settings.PLUGINS_CONFIG["netbox_fortimanager"]["fortimanager_host"],
                    settings.PLUGINS_CONFIG["netbox_fortimanager"]["fortimanager_user"],
                    settings.PLUGINS_CONFIG["netbox_fortimanager"]["fortimanager_pass"],
                )
            except Exception as err:  # pylint: disable=broad-except
                # Be very defensive so that broken Fortimanager doesn't break Netbox.
#                err = err
                pass

        data = fmgdata.devices
        table = tables.NetboxFortimanagerConfigTable(data)
        table.configure(request)
        if 'available_columns' in request.GET:
            a = request.GET['available_columns']
            desired = list(a.split(","))
            selectedcolumns = [name for name, _ in table.selected_columns]
            availablecolumns = [name for name, _ in table.available_columns]
            # if desiredcolumns is in availablecolumns, remove and add it to selectedcolumns
            table = tables.NetboxFortimanagerConfigTable(data)
            # selected_columns has no setter? how we add those fields
#            table.selected_columns = desired
            table.configure(request)
            # just return table panel instead of entire frame
#            return render( request, "inc/panel_table.html", { "table": table } )

        searchstr = "No Search String populated"
        newdata = deepcopy(data)
        newdata.clear()
        if 'q' in request.GET:
            # Search query
            # gets in here but doesn't seem to work
            searchstr = request.GET['q']
            if searchstr:
                for item in data:
                    found = False
                    if searchstr in item.name:
                        newdata.append(item)
                    if searchstr in item.serial:
                        newdata.append(item)
                    if searchstr in item.device_type:
                        newdata.append(item)

                data = newdata
                table = tables.NetboxFortimanagerConfigTable(data)
                table.configure(request)
                # just return table panel instead of entire frame
            return render( request, "inc/panel_table.html", { "table": table } )

        if 'export' in request.GET:

            # Export the current table view
            if request.GET['export'] == 'table':
#                table = self.get_table(data, request, False)
                columns = [name for name, _ in table.selected_columns]
                return self.export_table(table, columns)

            # Render an ExportTemplate
            elif request.GET['export']:
                template = get_object_or_404(ExportTemplate, content_types=content_type, name=request.GET['export'])
                return self.export_template(template, request)

            # Check for YAML export support on the model
            elif hasattr(model, 'to_yaml'):
                response = HttpResponse(self.export_yaml(), content_type='text/yaml')
                filename = 'netbox_{}.yaml'.format(self.queryset.model._meta.verbose_name_plural)
                response['Content-Disposition'] = 'attachment; filename="{}"'.format(filename)
                return response

            # Fall back to default table/YAML export
            else:
#                table = self.get_table(data, request, False)
                return self.export_table(table)

        context = {
            'model': model,
            'table': table,
            'actions': actions,
            'tenant': m[0],
            'searchstr': searchstr,
            'err': err,
        }

        return render( request, "fmgdevicelist.html", context )

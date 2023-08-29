import re

from extras.plugins import PluginTemplateExtension  # pylint: disable=import-error

from . import fortimanager

class FortimanagerStatus(PluginTemplateExtension):
    def __init__(self, context):
        super().__init__(context)
        self.settings = self.context["settings"].PLUGINS_CONFIG["netbox_fortimanager"]
        self.tenant = self.context["object"].name or ""  # name can be None.
        self.adom = self.context["object"].cf["Fortimanager_ADOM"]

    def left_page(self):
        """Adds a status table to the page."""
        extra_context = {
        }
        try:
            extra_context["fortimanager"] = velocloud.get_fmgdata(
                self.adom,
            )
        except Exception as err:  # pylint: disable=broad-except
            # Be very defensive so that broken Fortimanager doesn't break Netbox.
            extra_context["err"]=err
            pass
        return self.render("tenant_fortimanager_box.html", extra_context=extra_context)

class FortimanagerStatusTenant(VelocloudStatus):
    model = "tenancy.tenant"

template_extensions = [  # pylint: disable=invalid-name
    FortimanagerStatusTenant,
]

import re

from extras.plugins import PluginTemplateExtension  # pylint: disable=import-error

from . import fortimanager

class FortimanagerStatus(PluginTemplateExtension):
    def __init__(self, context):
        super().__init__(context)
        self.settings = self.context["settings"].PLUGINS_CONFIG["netbox_fortimanager"]
        self.tenant = self.context["object"].name or ""  # name can be None.
        self.fortimanager_adom = self.context["object"].cf["Fortimanager_ADOM"]
        self.fortimanager_host = self.settings["fortimanager_host"]
        self.fortimanager_user = self.settings["fortimanager_user"]
        self.fortimanager_pass = self.settings["fortimanager_pass"]

    def left_page(self):
        """Adds a status table to the page."""
        extra_context = {
        }
        if not(self.fortimanager_adom in (None, '')):
            try:
                extra_context["fortimanager"] = fortimanager.get_fmgdata(
                    self.fortimanager_adom,
                    self.fortimanager_host,
                    self.fortimanager_user,
                    self.fortimanager_pass,
                )
            except Exception as err:  # pylint: disable=broad-except
                # Be very defensive so that broken Fortimanager doesn't break Netbox.
                extra_context["err"]=err
                pass
        return self.render("tenant_fortimanager_box.html", extra_context=extra_context)

class FortimanagerStatusTenant(FortimanagerStatus):
    model = "tenancy.tenant"

template_extensions = [  # pylint: disable=invalid-name
    FortimanagerStatusTenant,
]

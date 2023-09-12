try:
    from extras.plugins import PluginConfig
except ImportError:
    # Dummy so install of wheel works without Netbox.
    class PluginConfig:
        pass

from .version import VERSION

class NetboxFortimanagerConfig(PluginConfig):
    """
    This class defines attributes for the NetBox Fortimanager plugin.
    """

    # Plugin package name
    name = "netbox_fortimanager"

    # Human-friendly name and description
    verbose_name = "Fortimanager"
    description = "Plugin to show Fortimanager information in Netbox"

    # Plugin version
    version = VERSION

    # Plugin author
    author = "Eric Krichbaum"
    author_email = "eric@telic.us"

    # Configuration parameters that MUST be defined by the user (if any)
    required_settings = ["fortimanager_host", "fortimanager_user", "fortimanager_pass"]

    # Default configuration parameter values, if not set by the user
    default_settings = {
    }

    # Base URL path. If not set, the plugin name will be used.
    base_url = "fortimanager"

    # Caching config
    caching_config = {}


config = NetboxFortimanagerConfig  # pylint: disable=invalid-name

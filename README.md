# Fortimanager Data in NetBox

Plugin to show Fortimanager data in NetBox on the tenant page.

![Preview](docs/images/preview.png)

## Installation

Add the plugin to your `PLUGINS` list in `configuration.py`:

```python
PLUGINS = [
    "netbox_fortimanager",
]

PLUGINS_CONFIG = {
    "netbox_fortimanager": {
        "fortimanager_host": "10.32.20.18",
        "fortimanager_user": "blahuserblah",
        "fortimanager_pass": "mysecretword",
    },
}
```

Add a custom fields to Tenancy -> Tenant:
    Fortimanager_ADOM type text
    
Create a user within the Fortimanager and grant API access.

## Tenant device display

The FortiManager device table displays live API data, not database-backed plugin
objects. It uses NetBox's `BaseTable` with explicitly declared columns and empty
text; `NetBoxTable` requires a Django model for custom fields and links.
The page uses `generic/_base.html` rather than the model-specific object-list
template, so database object actions and export controls are not displayed.

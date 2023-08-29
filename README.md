# Fortimanager Data in NetBox

Plugin to show Fortimanager data in NetBox on the tenant page.

![Preview](docs/images/preview.png)

## Installation

Add the plugin to your `PLUGINS` list in `configuration.py`:

```python
PLUGINS = [
    "netbox_fortimanager",
]
```

Add a custom fields to Tenancy -> Tenant:
    Fortimanager_ADOM type text
    

Plugin data:
    FortimanagerUser
    FortimanagerPassword


Create a user within the Fortimanager and grant API access.

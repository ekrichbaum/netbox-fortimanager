# VMWare SASE Status in NetBox

Plugin to show VMWare SASE status in NetBox on the tenant page.

![Preview](docs/images/preview.png)

## Installation

Add the plugin to your `PLUGINS` list in `configuration.py`:

```python
PLUGINS = [
    "netbox_vmware_sase",
]
```

Add 2 custom fields to Tenancy -> Tenant:
    VMWare_SASE_API_Token type text
    VMWare_SASE_Orchestrator type text

Create a user within the Enterprise within the SDWan Orchestrator. Login with that user and create an API token.

In a tenant, set the orchestrator link (with trailing /) and API key created in previous step.

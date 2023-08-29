import requests
import json
from types import SimpleNamespace as Namespace
from dcim.models import Device
from dcim.models import Site

def get_fmgdata(adom: str, host: str, user: str, pass: str):
    """Fetches data from fortimanager."""
    retval = type('sdwan', (), {})()
    url=("https://%s/jsonrpc" % host)
    retval.url = url
    body = "{ \"id\": 1, \"method\": \"exec\", \"params\": [{ \"data\": { \"user\": \"%s\", \"passwd\": \"%s\" }, \"url\": \"/sys/login/user\" }] }" % (user, pass)
    response = requests.post(url, data=body)

    retval.error = ""
    try:
        response = requests.post(url, headers=headers)
        response.raise_for_status()
        # Code here will only run if the request is successful
    except requests.exceptions.HTTPError as errh:
        retval.error = errh
    except requests.exceptions.ConnectionError as errc:
        retval.error = errc
    except requests.exceptions.Timeout as errt:
        retval.error = errt
    except requests.exceptions.RequestException as err:
        retval.error = err

    data = json.loads(response.text, object_hook=lambda d: Namespace(**d))

        for edge in data:
        try:
            d = Device.objects.get(serial=edge.serialNumber)
            edge.devicematch="Device exists"
            edge.deviceurl=d.get_absolute_url()
        except Device.DoesNotExist:
            edge.devicematch="No matching serial"
            edge.deviceurl=""
        except Device.MultipleObjectsReturned:
            edge.devicematch="Duplicate netbox serials"
            edge.deviceurl=""
        try:
            s = Site.objects.get(name=edge.name)
            edge.sitematch="Site exists"
            edge.siteurl=s.get_absolute_url()
        except Site.DoesNotExist:
            edge.sitematch="No matching site"
            edge.siteurl=""

    retval.data = data

    return retval

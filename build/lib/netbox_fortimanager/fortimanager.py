import requests
import json
from types import SimpleNamespace as Namespace
from dcim.models import Device
from dcim.models import Site
from requests.packages.urllib3.exceptions import InsecureRequestWarning

def get_data(adom: str, host: str, user: str, passwd: str):
    """Fetches data from fortimanager."""
    retval = type('fortimanager', (), {})()
    url=("https://%s/jsonrpc" % host)
    retval.url = url
    body = "{ \"id\": 1, \"method\": \"exec\", \"params\": [{ \"data\": { \"user\": \"%s\", \"passwd\": \"%s\" }, \"url\": \"/sys/login/user\" }] }" % (user, passwd)
    retval.error = ""
    requests.packages.urllib3.disable_warnings(InsecureRequestWarning)
    try:
        response = requests.post(url, verify=False, data=body)
        response.raise_for_status()
        data = json.loads(response.text, object_hook=lambda d: Namespace(**d))
        retval.data = data
    except requests.exceptions.HTTPError as errh:
        retval.error = errh
    except requests.exceptions.ConnectionError as errc:
        retval.error = errc
    except requests.exceptions.Timeout as errt:
        retval.error = errt
    except requests.exceptions.RequestException as err:
        retval.error = err
    if retval.data.result[0].status.code == 0:
        sessiontoken = data.session
        adominfobody = "{ \"method\": \"get\", \"params\": [{ \"url\": \"/dvmdb/adom/%s/device\" }], \"session\": \"%s\", \"verbose\": 1, \"id\": 1 }" % (adom, sessiontoken)
        response = requests.post(url, verify=False, data=adominfobody)
        data = json.loads(response.text, object_hook=lambda d: Namespace(**d))
        for device in data.result[0].data:
            tempnum = float(device.os_ver)+(device.mr * 0.1)
            device.realver = "%s.%s" % (str(tempnum), device.patch)
            #
            # copy some fields to more netboxy fields
            device.serial = device.sn
            device.device_type = device.platform_str
            # this will make tables, etc. more standard later
            #
            try:
                d = Device.objects.get(serial=device.sn)
                device.devicematch="Device exists"
                device.deviceurl=d.get_absolute_url()
            except Device.DoesNotExist:
                device.devicematch="No matching serial"
                device.deviceurl=""
            except Device.MultipleObjectsReturned:
                device.devicematch="Duplicate netbox serials"
                device.deviceurl=""
        retval.devices = data.result[0].data
    else:
        retval.error = data.result[0].status.message
    return retval

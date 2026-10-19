import json
import requests
from types import SimpleNamespace as Namespace
from dcim.models import Device
from requests.packages.urllib3.exceptions import InsecureRequestWarning


def get_data(adom: str, host: str, user: str, passwd: str):
    """Fetches data from fortimanager."""
    retval = Namespace(url=f"https://{host}/jsonrpc", error="", devices=[])
    url = retval.url
    body = (
        '{ "id": 1, "method": "exec", "params": [{ "data": { "user": "%s", '
        '"passwd": "%s" }, "url": "/sys/login/user" }] }' % (user, passwd)
    )
    requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

    try:
        response = requests.post(url, verify=False, data=body)
        response.raise_for_status()
        data = json.loads(response.text, object_hook=lambda d: Namespace(**d))
    except (requests.exceptions.RequestException, json.JSONDecodeError) as error:
        retval.error = f"Unable to log in to FortiManager: {error}"
        return retval

    try:
        login_result = data.result[0]
        if login_result.status.code != 0:
            retval.error = login_result.status.message
            return retval
        sessiontoken = data.session
    except (AttributeError, IndexError, TypeError):
        retval.error = "FortiManager returned an invalid login response."
        return retval

    adominfobody = (
        '{ "method": "get", "params": [{ "url": "/dvmdb/adom/%s/device" }], '
        '"session": "%s", "verbose": 1, "id": 1 }' % (adom, sessiontoken)
    )
    try:
        response = requests.post(url, verify=False, data=adominfobody)
        response.raise_for_status()
        data = json.loads(response.text, object_hook=lambda d: Namespace(**d))
    except (requests.exceptions.RequestException, json.JSONDecodeError) as error:
        retval.error = f"Unable to retrieve devices from FortiManager: {error}"
        return retval

    try:
        device_result = data.result[0]
        if device_result.status.code != 0:
            retval.error = device_result.status.message
            return retval
        devices = device_result.data
    except (AttributeError, IndexError, TypeError):
        retval.error = "FortiManager returned an invalid device response."
        return retval

    if not isinstance(devices, list):
        retval.error = "FortiManager returned an invalid device list."
        return retval

    try:
        for device in devices:
            tempnum = float(device.os_ver) + (device.mr * 0.1)
            device.realver = "%s.%s" % (str(tempnum), device.patch)
            device.serial = device.sn
            device.device_type = device.platform_str
            try:
                netbox_device = Device.objects.get(serial=device.sn)
                device.devicematch = "Device exists"
                device.deviceurl = netbox_device.get_absolute_url()
            except Device.DoesNotExist:
                device.devicematch = "No matching serial"
                device.deviceurl = ""
            except Device.MultipleObjectsReturned:
                device.devicematch = "Duplicate NetBox serials"
                device.deviceurl = ""
    except (AttributeError, TypeError, ValueError):
        retval.error = "FortiManager returned a device with invalid version information."
        return retval

    retval.devices = devices
    return retval

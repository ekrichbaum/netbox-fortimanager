import requests
import json
from types import SimpleNamespace as Namespace
from dcim.models import Device
from dcim.models import Site

def get_fmgdata(adom: str, host: str, user: str, passwd: str):
    """Fetches data from fortimanager."""
    retval = type('fmg', (), {})()
    url=("https://%s/jsonrpc" % host)
    retval.url = url
    body = "{ \"id\": 1, \"method\": \"exec\", \"params\": [{ \"data\": { \"user\": \"%s\", \"passwd\": \"%s\" }, \"url\": \"/sys/login/user\" }] }" % (user, passwd)
    retval.error = ""
    try:
        response = requests.post(url, data=body)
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

    # check the session token    
    data = json.loads(response.text, object_hook=lambda d: Namespace(**d))


    retval.data = data

    return retval

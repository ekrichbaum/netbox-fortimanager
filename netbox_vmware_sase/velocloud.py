import requests
import json
from types import SimpleNamespace as Namespace

def get_vcodata(orchestrator: str, token: str):
    """Fetches data from sdwawn using orchestrator and token."""
    retval = type('sdwan', (), {})()
    url=("%sportal/rest/enterprise/getEnterpriseEdges" % orchestrator)
    retval.url = url

    headers = {'Authorization': "Token {}".format(token)}
    response = requests.post(url, headers=headers)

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

    retval.data = json.loads(response.text, object_hook=lambda d: Namespace(**d))

    return retval

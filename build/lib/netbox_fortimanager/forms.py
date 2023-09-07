#from django import forms
#from netbox.forms import NetBoxModelForm, NetBoxModelFilterSetForm
##from dcim.models import Site, Device, DeviceType 
##from circuits.models import Circuit
#from utilities.forms.fields import TagFilterField, CommentField, DynamicModelChoiceField
#from .models import FortimanagerDevice 


#### Site Document Form & Filter Form
#class FortimanagerDeviceForm(NetBoxModelForm):
#    class Meta:
#        model = FortimanagerDevice
#        fields = ('name', 'desc',  'device_type', 'serial', 'realver', 'os_ver', 'mr', 'patch', 'devicematch')

#class FortimanagerDeviceFilterForm(NetBoxModelFilterSetForm):
#    model = FortimanagerDevice

#    name = forms.CharField(
#        required=False
#    )

#    tag = TagFilterField(model)


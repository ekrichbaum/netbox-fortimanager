#from netbox.filtersets import NetBoxModelFilterSet
#from .models import FortimanagerDevice
#from django.db.models import Q

#class FortimanagerDeviceFilterSet(NetBoxModelFilterSet):

#    class Meta:
#        model = FortimanagerDevice
#        fields = ('name', 'device_type', 'serial')

#    def search(self, queryset, name, value):
#        if not value.strip():
#            return queryset
#        return queryset.filter(
#            Q(name__icontains=value) |
#            Q(document__icontains=value)
#        )

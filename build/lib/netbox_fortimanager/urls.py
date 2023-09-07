from django.urls import path
from . import models, views

urlpatterns = (
    path('tenancy/tenants/<int:pk>/fortimanager/', views.TenantFortimanagerDeviceListView.as_view(), name='fortimanagerdevice_list'),
)

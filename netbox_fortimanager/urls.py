from django.urls import path
from . import views

urlpatterns = (
    path('tenancy/tenants/<int:pk>/fortimanager/', views.FortiManagerDeviceListView.as_view(), name='fortimanagerdevice_list'),
)

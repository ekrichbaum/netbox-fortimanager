from django.core.exceptions import ValidationError
from django.db import models
from django.urls import reverse
from netbox.models import NetBoxModel

class NetboxFortimanagerConfig(NetBoxModel):
    name = models.CharField(
        max_length=50,
        blank=True
    )
    desc = models.CharField(
        max_length=50,
        blank=True
    )
    device_type = models.CharField(
        max_length=50,
        blank=True
    )
    serial = models.CharField(
        max_length=50,
        blank=True
    )
    realver = models.CharField(
        max_length=50,
        blank=True
    )
    os_ver = models.CharField(
        max_length=50,
        blank=True
    )
    mr = models.IntegerField(
        blank=True
    )
    patch = models.IntegerField(
        blank=True
    )
    deviceurl = models.URLField(
        max_length=50,
        blank=True
    )
    devicematch = models.CharField(
        max_length=50,
        blank=True
    )

    class Meta:
        ordering = ('name',)
        verbose_name_plural = "Fortimanager Devices"
        verbose_name = "Fortimanager Device"

    @property
    def __str__(self):
        if self.name:
            return self.name

        if self.desc:
            return self.desc

        if self.device_type:
            return self.device_type

        if self.serial:
            return self.serial

        if self.realver:
            return self.realver

        if self.os_ver:
            return self.osver

        if self.devicematch:
            return self.devicematch

        if self.deviceurl:
            return self.deviceurl

        return ""

    def clean(self):
        super().clean()

    def get_absolute_url(self):
        return reverse('plugins:netbox_fortimanager:netboxfortimanagerconfig', args=[self.pk])

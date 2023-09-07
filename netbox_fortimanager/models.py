from django.core.exceptions import ValidationError
from django.db import models
from django.urls import reverse

from netbox.models import NetBoxModel

class FortimanagerDevice(NetBoxModel):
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
    mr = models.CharField(
        max_length=50,
        blank=True
    )
    patch = models.CharField(
        max_length=50,
        blank=True
    )
    deviceurl = models.CharField(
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
    def size(self):
        """
        Wrapper around `document.size` to suppress an OSError in case the file is inaccessible. Also opportunistically
        catch other exceptions that we know other storage back-ends to throw.
        """
        expected_exceptions = [OSError]

        try:
            from botocore.exceptions import ClientError
            expected_exceptions.append(ClientError)
        except ImportError:
            pass

        try:
            return self.document.size
        except:
            return None

    @property
    def __str__(self):
        if self.name:
            return self.name

        if self.external_url:
            return self.external_url

        filename = self.document.name.rsplit('/', 1)[-1]
        return filename.split('_', 1)[1]

    def clean(self):
        super().clean()

    def get_absolute_url(self):
        return reverse('plugins:netbox_fortimanager:FortimanagerDevice', args=[self.pk])

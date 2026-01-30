from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

class CustomUser(AbstractUser):
    bio = models.TextField(_("bio"), blank=True)
    avatar = models.ImageField(_("avatar"), upload_to='avatars/', blank=True, null=True)
    date_of_birth = models.DateField(_("date of birth"), blank=True, null=True)

    def __str__(self):
        return self.username

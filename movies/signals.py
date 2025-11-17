from typing import Type
from django.db.models.signals import post_save
from django.dispatch import reciever
from django.contrib.auth import get_user_model
from django.db.models.base import ModelBase
from .models import UserMoviePreferences
from django.contrib.auth.models import User

# User = get_user_model()
@reciever(post_save, sender=User)
def create_or_update_user_movie_preferences(sender:Type[ModelBase], instance:User, created:bool, **kwargs)->None:
    if created:
        UserMoviePreferences.objects.create(user=instance)
    else:
        instance.movie_preferences.save()
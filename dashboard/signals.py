from django.contrib.auth.models import User
from .models import Profile
from django.db.models.signals import post_save
from django.dispatch import receiver

#signal help to create invocation when a user is created in user table authomatically a profile is created for the user 
#kwargs is key word argument
@receiver(post_save, sender = User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(customer = instance)


@receiver(post_save, sender = User)
def save_profile(sender, instance,**kwargs):
    instance.profile.save()
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Store, Rating

admin.site.register(User, UserAdmin)
admin.site.register(Store)
admin.site.register(Rating)
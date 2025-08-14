from django.contrib import admin
from .models import Profile, InteriorDesigner, Design


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'contact_number')
    search_fields = ('user__username', 'user__email', 'contact_number')
    list_filter = ('role',)


@admin.register(InteriorDesigner)
class InteriorDesignerAdmin(admin.ModelAdmin):
    list_display = ('user', 'years_of_experience', 'specialization')
    search_fields = ('user__username', 'user__email', 'specialization')
    list_filter = ('years_of_experience',)


@admin.register(Design)
class DesignAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'created_at')
    search_fields = ('name', 'user__username')

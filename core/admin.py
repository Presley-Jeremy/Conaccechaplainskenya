from django.contrib import admin
from .models import BlogPost, GalleryPhoto, ContactMessage, Activity


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at', 'published')
    prepopulated_fields = {'slug': ('title',)}
    list_filter = ('published', 'created_at')
    search_fields = ('title', 'content')


@admin.register(GalleryPhoto)
class GalleryPhotoAdmin(admin.ModelAdmin):
    list_display = ('title', 'activity_date')
    search_fields = ('title', 'description')


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ('title', 'activity_date', 'created_at')
    search_fields = ('title', 'description')
    list_filter = ('activity_date',)
    ordering = ('-activity_date', '-created_at')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'read')
    list_filter = ('read', 'created_at')
    search_fields = ('name', 'email', 'subject')


admin.site.site_header = "Connace Chaplains Kenya"
admin.site.site_title = "Connace Chaplains Kenya Admin"
admin.site.index_title = "Connace Chaplains Kenya Dashboard"
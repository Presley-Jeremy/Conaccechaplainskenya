from django.contrib import admin
import csv
from django.http import HttpResponse
from .models import BlogPost, GalleryPhoto, ContactMessage, Activity, TrainingRegistration


@admin.register(TrainingRegistration)
class TrainingRegistrationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone_number', 'location', 'activity', 'created_at')
    list_filter = ('activity', 'created_at')
    search_fields = ('full_name', 'email', 'phone_number', 'location')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
    actions = ['export_as_csv']

    @admin.action(description="Export Selected Registrations to CSV")
    def export_as_csv(self, request, queryset):
        meta = self.model._meta
        field_names = [field.name for field in meta.fields]

        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename={meta.verbose_name_plural}.csv'
        writer = csv.writer(response)

        writer.writerow(field_names)
        for obj in queryset:
            writer.writerow([getattr(obj, field) for field in field_names])

        return response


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
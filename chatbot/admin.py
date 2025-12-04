from django.contrib import admin
from .models import Course, Communication

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'duration', 'fees', 'timing', 'created_at')
    list_filter = ('created_at', 'duration')
    search_fields = ('name', 'description', 'instructor')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'instructor')
        }),
        ('Course Details', {
            'fields': ('duration', 'fees', 'timing', 'prerequisites')
        }),
        ('Content', {
            'fields': ('syllabus',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Communication)
class CommunicationAdmin(admin.ModelAdmin):
    list_display = ('trigger_keyword', 'message_type', 'is_active', 'created_at')
    list_filter = ('message_type', 'is_active', 'created_at')
    search_fields = ('trigger_keyword', 'message')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Message Configuration', {
            'fields': ('trigger_keyword', 'message_type', 'is_active')
        }),
        ('Content', {
            'fields': ('message',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

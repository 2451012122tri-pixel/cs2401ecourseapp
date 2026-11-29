from django.contrib import admin
from django.db.models import Count
from django.template.response import TemplateResponse
from django.utils.safestring import mark_safe
from django import forms
from ckeditor_uploader.widgets import CKEditorUploadingWidget
from django.urls import path

from courses.models import Category, Course, Lesson, Tag

class LessonForm(forms.ModelForm):
    content = forms.CharField(widget=CKEditorUploadingWidget)

    class Meta:
        model = Lesson
        fields = '__all__'

class LessonInlineAdmin(admin.StackedInline):
    model = Lesson
    fk_name = 'course'

class CourseAdmin(admin.ModelAdmin):
    inlines = [LessonInlineAdmin, ]

class LessonAdmin(admin.ModelAdmin):
    list_display = ['id', 'subject', 'created_date', 'updated_date', 'course']
    list_filter = ['subject', 'created_date']
    search_fields = ['subject', 'course__subject']
    readonly_fields = ['image_view']
    form = LessonForm

    def image_view(self, lesson):
        return mark_safe(f'<img src="/static/{lesson.image.name}" width="200" />')

    class Media:
        css = {
            'all': ('/static/css/style.css', )
        }

class MyAdminSite(admin.AdminSite):
    site_header = 'eCourseApp'

    def get_urls(self):
        return [
            path('stats/', self.stats_view)
        ] + super().get_urls()

    def stats_view(self, request):
        stats = Category.objects.annotate(count=Count('course__id')).values('id', 'name', 'count')

        return TemplateResponse(request, 'admin/stats.html', {
            'stats': stats
        })

admin_site = MyAdminSite()

# Register your models here.
admin_site.register(Category)
admin_site.register(Course, CourseAdmin)
admin_site.register(Lesson, LessonAdmin)
admin_site.register(Tag)
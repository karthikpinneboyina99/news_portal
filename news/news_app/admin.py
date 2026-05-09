from django.contrib import admin

# Register your models here.

from .models import News_app,news_category,contractus,news_sub_category,logo

# Admin panel

class NewsAdmin(admin.ModelAdmin):
    list_display = ('id','name','is_published','created_at')
    list_display_links = ('id','name')
    list_filter = ('is_published',)
    list_editable = ('is_published',)
    search_fields = ('name','id')
    ordering = ('id',)

admin.site.register(News_app,NewsAdmin)
admin.site.register(news_category)
admin.site.register(contractus)
admin.site.register(news_sub_category)
admin.site.register(logo)



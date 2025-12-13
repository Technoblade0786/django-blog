from django.contrib import admin
from .models import Category , Blog
# Register your models here.


class BlogAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug' : ('title',)} # IT REPEAT THE THE TITLE TO AND SUB-HEAD
    list_display = ('status','title' , 'author' , 'is_featured') # SHOW THE DETAILS LIKE (DRAFT , CAT , ETC)
    
    search_fields = ('category__category_name','id' , 'title' , 'status') # search bar added
    
admin.site.register(Category)
admin.site.register(Blog,BlogAdmin)



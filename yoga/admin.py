from django.contrib import admin

# Register your models here.
from yoga.models import YogaPose
from yoga.models import YogaClass


class YogaPoseAdmin(admin.ModelAdmin):
    list_display = ("name", "sanskrit_name", "description", "benifits", "level")

class YogaClassAdmin(admin.ModelAdmin):
    list_display = ("title","description","duration","level","teacher")
    
admin.site.register(YogaPose,YogaPoseAdmin)
admin.site.register(YogaClass,YogaClassAdmin)



from django.contrib import admin
from .models import*


# Register your models here.

admin.site.register(User)
admin.site.register(Contact)
admin.site.register(Books)
admin.site.register(Courses)
# admin.site.register(Diploma)
admin.site.register(Redem)
admin.site.register(Enrollform)
admin.site.register(Event)
admin.site.register(EventRegistration)
admin.site.register(Journal)
admin.site.register(Archive)

admin.site.register(JournalArticle)

from django.contrib import admin
from .models import Candidate, Job, Recommendation


admin.site.register(Candidate)
admin.site.register(Job)
admin.site.register(Recommendation)
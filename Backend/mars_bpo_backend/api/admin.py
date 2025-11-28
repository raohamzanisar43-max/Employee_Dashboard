from django.contrib import admin
from .models import Employee, Attendance, Payroll, Letter, Banking

admin.site.register(Employee)
admin.site.register(Attendance)
admin.site.register(Payroll)
admin.site.register(Letter)
admin.site.register(Banking)

admin.site.site_header = "Mars BPO Admin"          
admin.site.site_title = "Mars BPO Dashboard"       
admin.site.index_title = "Welcome to Mars BPO"
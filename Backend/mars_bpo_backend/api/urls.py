from rest_framework import routers
from django.urls import path, include
from .views import (
    EmployeeViewSet,
    AttendanceViewSet,
    PayrollViewSet,
    LetterViewSet,
    BankingViewSet,
    register_user,
    login_user,
)

# 🔹 Router setup
router = routers.DefaultRouter()
router.register(r'employees', EmployeeViewSet)
router.register(r'attendance', AttendanceViewSet)
router.register(r'payroll', PayrollViewSet)
router.register(r'letters', LetterViewSet)
router.register(r'banking', BankingViewSet)

# 🔹 URL patterns
urlpatterns = [
    path('', include(router.urls)),                          # ✔️ NO extra 'api/'
    path('auth/register/', register_user, name='register'),  # ✔️ Relative to 'api/'
    path('auth/login/', login_user, name='login'),
]

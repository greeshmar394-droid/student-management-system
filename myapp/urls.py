from django.urls import path
from .views import home,add_student, update_student, delete_student
urlpatterns = [
    path('', home, name='home'),
    path( 'add/', add_student, name='add_student'),
    path('update/<int:id>/', update_student, name='update_student'),
    path('delete/<int:id>/', delete_student, name='delete_student'),
]

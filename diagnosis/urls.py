from django.urls import path 
from . import views


urlpatterns = [
    path('', views.diagnosis_view, name='diagnosis'),
    path('analysis/', views.analysis_view, name='full_diagnosis'),
    path('guidelines/', views.guidelines_view, name='guidelines'),
    #path('logout/', views.logout_view, name='logout'),
]


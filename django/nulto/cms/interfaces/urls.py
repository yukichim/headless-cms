from django.urls import path
from .views import *
urlpatterns = [
    path('auth/login/', LoginView.as_view()),
    path('schemas/', ContentTypeListView.as_view()),
    path('contents/', ContentItemListView.as_view()),
]

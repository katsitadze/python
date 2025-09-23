from django.urls import path
from .views import PostCreateListView

urlpatterns = [
    path('create/', PostCreateListView.as_view(), name='post-create'),
]
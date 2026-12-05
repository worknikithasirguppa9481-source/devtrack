
from django.urls import path
from . import views

urlpatterns = [
    path("reporters/", views.reporter_list, name="reporter_list"),
    path("reporters/<int:reporter_id>/", views.reporter_detail, name="reporter_detail"),
    path("issues/", views.issue_list, name="issue_list"),
]

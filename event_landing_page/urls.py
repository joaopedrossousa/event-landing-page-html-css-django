from django.urls import path
from event_landing_page.views import index


urlpatterns = [
    path("", index, name="index"),
]

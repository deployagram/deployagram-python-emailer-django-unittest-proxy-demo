from django.urls import path

from emailer.views import receive_email

urlpatterns = [
    path("Emailer/email", receive_email, name="email"),
]

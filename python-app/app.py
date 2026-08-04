import sys
from django.conf import settings
from django.core.management import execute_from_command_line
from django.http import HttpResponse
from django.urls import path

settings.configure(
    DEBUG=True,
    SECRET_KEY='secret-key',
    ROOT_URLCONF=__name__,
    ALLOWED_HOSTS=['*'],
)

def index(request):
    return HttpResponse("Hello from Django (Python-app)!")

urlpatterns = [
    path('', index),
    path('python/', index),
]

if __name__ == '__main__':
    execute_from_command_line(sys.argv)
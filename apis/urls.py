from django.urls import path
from .views import ingest,query

urlpatterns = [
    path('ingest/', ingest),
     path('query/', query),
]
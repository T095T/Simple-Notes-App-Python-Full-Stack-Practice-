from django.urls import path,include
from .views import *

urlpatterns = [
    path('notes/', NoteListCreateView.as_view(), name='note-list-create'),
    path('notes/delete/<int:pk>/', NoteDeleteView.as_view(), name='note-delete'),
    
]
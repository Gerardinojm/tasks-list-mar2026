from django.views.generic import ListView
from .models import Task

# Create your views here.
class TaskListView(ListView):
    template_name = 'tasks_list.html'
    model = Task
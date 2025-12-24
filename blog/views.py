from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, DeleteView, CreateView,UpdateView

from .models import BlogModel

class BlogListView(ListView):
    model = BlogModel
    template_name = 'home.html'
    # context_object_name = 'blogs'

class NewsUpdateView(UpdateView):
    model = BlogModel 
    fields = '__all__'
    template_name = 'news_edit.html'
    success_url = reverse_lazy('blog_list_view')   

class NewsCreateView(CreateView):
    model = BlogModel
    template_name = 'news_create.html'
    fields = '__all__'
    success_url = reverse_lazy('blog_list_view')



class BlogDetaiLView(DetailView):
    model = BlogModel
    template_name = 'blog_detail.html'


class NewsDeleteView(DeleteView):
    model = BlogModel
    template_name = 'takrorlash_news.html'  
    success_url = reverse_lazy('blog_list_view')






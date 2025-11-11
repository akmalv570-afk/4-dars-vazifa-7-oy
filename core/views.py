from django.shortcuts import render
from django.views.generic import ListView,TemplateView,CreateView,DeleteView,FormView
from .models import CustomUser
from .forms import SingUpForm,PostCreateForm
from django.urls import reverse_lazy
from django.contrib.auth import login,authenticate,get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin,PermissionRequiredMixin,UserPassesTestMixin
from .models import Post
from django.contrib.auth.models import Group

User = get_user_model()

class HomeView(LoginRequiredMixin,TemplateView):
    template_name = "core/index.html"
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["user"] = self.request.user
        return context
    

class SecureView(LoginRequiredMixin,TemplateView):
    template_name = 'core/secure.html'
    
    
class SingUpView(CreateView):
    template_name = "core/singup.html"
    form_class = SingUpForm
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        user = form.save()

        group = Group.objects.get_or_create('user')
        user.ge
        
        username = form.cleaned_data['username']
        password = form.cleaned_data['password1']

        user = authenticate(self.request,username = username,password = password)
        if user:
            login(self.request,user)

        return super().form_valid(form)


class PostCreateView(LoginRequiredMixin,PermissionRequiredMixin,FormView):
    template_name = 'core/post-create.html'
    form_class = PostCreateForm
    success_url = reverse_lazy('posts ')
    permission_required = 'core.add_post'
    raise_exception = True

    def form_valid(self, form):
        title = form.cleaned_data['title']
        content = form.cleaned_data['content']
        Post.objects.create(title = title,content = content,author = self.request.user)
        return super().form_valid(form)
    

class PostDeleteView(LoginRequiredMixin,UserPassesTestMixin,DeleteView):
    model = Post
    success_url = reverse_lazy('posts')
    permission_required  = 'core.add_post'
    raise_exception = True

    def test_func(self):
        user = self.request.user
        author = self.get_object().author
        print ('user:',user)
        print('author:',author)
        return user.has_perm('core.delete_post') and user == author


class PostListView(ListView):
    template_name = 'core/post-list.html'
    model = Post
    context_object_name = 'posts'





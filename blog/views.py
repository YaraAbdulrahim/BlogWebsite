from django.http import HttpResponse
from django.template import loader
from django.contrib.auth.models import User
from .models import Post, Comment, Category


def main(request):
    template = loader.get_template('main.html')
    return HttpResponse(template.render())


def users(request):
    myusers = User.objects.all()
    template = loader.get_template('users.html')
    return HttpResponse(template.render({'myusers': myusers}, request))


def blogs(request):
    myblogs = Post.objects.all()
    template = loader.get_template('blogs.html')
    return HttpResponse(template.render({'myblogs': myblogs}, request))


def comments(request):
    mycomments = Comment.objects.all()
    template = loader.get_template('comments.html')
    return HttpResponse(template.render({'mycomments': mycomments}, request))


def categories(request):
    mycategories = Category.objects.all()
    template = loader.get_template('categories.html')
    return HttpResponse(template.render({'mycategories': mycategories}, request))


def blogdetails(request, id):
    myblog = Post.objects.get(id=id)
    template = loader.get_template('blogdetails.html')
    return HttpResponse(template.render({'myblog': myblog}, request))
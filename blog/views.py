from django.shortcuts import render
from .models import Author, Post

def post_list(request):
    posts = Post.objects.all()
    return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail(request, pk):
    post = Post.objects.get(pk=pk)
    comments = post.comments.all()
    return render(request, 'blog/post_detail.html', {'post': post, 'comments': comments})

def author_posts(request, author_id):
    author = Author.objects.get(pk=author_id)
    posts = Post.objects.filter(author=author)
    return render(request, 'blog/author_posts.html', {'author': author, 'posts': posts})

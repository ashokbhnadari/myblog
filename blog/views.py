from django.shortcuts import render
from .models import Post
from django.shortcuts import get_object_or_404


def post_list(request):
    posts = Post.objects.filter(status='published').order_by('-created_at')
    context = {'posts': posts}
    return render(request, 'blog/post_list.html', context)

def post_detail(request, pk):
    post=get_object_or_404(Post, pk=pk, status='published')
    context={'post':post}
    return render(request,'blog/post_detail.html',context)
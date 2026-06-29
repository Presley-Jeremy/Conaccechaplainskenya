from django.shortcuts import render, get_object_or_404
from .models import BlogPost, GalleryPhoto, ContactMessage, Activity

def home(request):
    recent_posts = BlogPost.objects.filter(published=True).order_by('-created_at')[:3]
    recent_photos = GalleryPhoto.objects.order_by('-id')[:3]

    return render(request, 'core/home.html', {
        'recent_posts': recent_posts,
        'recent_photos': recent_photos,
    })

def about(request):
    return render(request, 'core/about.html')

def activities(request):
    activities = Activity.objects.order_by('-id')
    return render(request, 'core/activities.html', {
        'activities': activities
    })

def blog(request):
    posts = BlogPost.objects.filter(published=True).order_by('-created_at')
    return render(request, 'core/blog.html', {'posts': posts})

def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, published=True)
    return render(request, 'core/blog_detail.html', {'post': post})

def gallery(request):
    photos = GalleryPhoto.objects.order_by('-id')
    return render(request, 'core/gallery.html', {'photos': photos})

def contact(request):
    success = False

    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            subject=request.POST.get('subject'),
            message=request.POST.get('message'),
        )
        success = True

    return render(request, 'core/contact.html', {'success': success})
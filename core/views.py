from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import BlogPost, GalleryPhoto, ContactMessage, Activity
from .forms import TrainingRegistrationForm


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


def register_training(request, activity_id=None):
    selected_activity = None
    if activity_id:
        selected_activity = get_object_or_404(Activity, id=activity_id)

    if request.method == 'POST':
        form = TrainingRegistrationForm(request.POST)
        if form.is_valid():
            registration = form.save(commit=False)
            if selected_activity:
                registration.activity = selected_activity
            registration.save()
            
            messages.success(request, "Your registration has been submitted successfully!")
            
            # Redirect back to the form so the success message displays
            if activity_id:
                return redirect('register_activity', activity_id=activity_id)
            return redirect('register')
    else:
        form = TrainingRegistrationForm()

    return render(request, 'core/register.html', {
        'form': form,
        'selected_activity': selected_activity
    })
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Post, Comment, Profile
from .forms import PostForm, CommentForm, ProfileUpdateForm 
from django.http import JsonResponse


# 1. Home Feed
@login_required
def home(request):
    posts = Post.objects.all().order_by('-date_posted')
    return render(request, 'feed/home.html', {'posts': posts})

# 2. Create Post
@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Post created successfully!')
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'feed/post_form.html', {'form': form})

# 3. Update Post
@login_required
def update_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.user != post.author:
        return redirect('home')
    
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PostForm(instance=post)
    return render(request, 'feed/post_form.html', {'form': form})

# 4. Delete Post
@login_required
def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.user == post.author:
        post.delete()
        messages.success(request, 'Post deleted!')
    return redirect('home')

# 5. Like Feature
@login_required
def like_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)
    return redirect('home')

# 6. Add Comment
@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            return redirect('home')
    return redirect('home')

# 7. Edit Profile (New Feature)
@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if form.is_valid():
            form.save()
            return redirect('user-profile', username=request.user.username)
    else:
        form = ProfileUpdateForm(instance=request.user.profile)

    return render(request, 'feed/edit_profile.html', {'form': form})

# 8. User Profile Display
@login_required
def user_profile(request, username):
    target_user = get_object_or_404(User, username=username)
    
    try:
        target_profile = target_user.profile
    except Profile.DoesNotExist:
        target_profile = Profile.objects.create(user=target_user)

    user_posts = Post.objects.filter(author=target_user).order_by('-date_posted')
    
    is_following = False
    if request.user in target_profile.followers.all():
        is_following = True

    context = {
        'target_user': target_user,
        'posts': user_posts,
        'post_count': user_posts.count(),
        'follower_count': target_profile.followers.count(),
        'following_count': target_user.following.count(),
        'is_following': is_following,
    }
    return render(request, 'feed/profile.html', context)

# 9. Follow User
@login_required
def follow_user(request, username):
    target_user = get_object_or_404(User, username=username)
    target_profile = target_user.profile
    
    if target_user == request.user:
        return redirect('user-profile', username=username)

    if request.user in target_profile.followers.all():
        target_profile.followers.remove(request.user)
    else:
        target_profile.followers.add(request.user)
        
    return redirect('user-profile', username=username)

# 10. Search Users View
@login_required
def search_users(request):
    query = request.GET.get('q')
    results = []
    
    if query:
        results = User.objects.filter(username__icontains=query)
    
    return render(request, 'feed/search.html', {'results': results, 'query': query})


def search_users(request):
    return render(request, 'feed/search.html')


def search_users_json(request):
    query = request.GET.get('q', '')
    results = []
    
    if query:
        users = User.objects.filter(username__icontains=query)[:10]
        
        for user in users:
            if hasattr(user, 'profile') and user.profile.image:
                image_url = user.profile.image.url
            else:
                image_url = 'https://cdn-icons-png.flaticon.com/512/149/149071.png'

            results.append({
                'username': user.username,
                'image': image_url,
                'url': f'/profile/{user.username}/'
            })
    
    return JsonResponse({'results': results})
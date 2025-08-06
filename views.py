from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Post, Comment, Like, Follower

# 🏠 Home Page View
def home(request):
    posts = Post.objects.all().order_by('-timestamp')

    liked_posts = set()
    following_ids = set()
    follower_count = 0
    following_count = 0

    if request.user.is_authenticated:
        liked_posts = set(
            Like.objects.filter(user=request.user).values_list('post_id', flat=True)
        )
        following_ids = set(
            Follower.objects.filter(follower=request.user).values_list('user_id', flat=True)
        )
        follower_count = Follower.objects.filter(user=request.user).count()
        following_count = Follower.objects.filter(follower=request.user).count()

    return render(request, 'home.html', {
        'posts': posts,
        'liked_posts': liked_posts,
        'following_ids': following_ids,
        'follower_count': follower_count,
        'following_count': following_count,
    })

# 🔐 Login View
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')

# 🆕 Register View
def user_register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        User.objects.create_user(username=username, password=password)
        return redirect('login')
    return render(request, 'register.html')

# 🚪 Logout View
def user_logout(request):
    logout(request)
    return redirect('login')

# 📝 Create Post
@login_required
def create_post(request):
    if request.method == 'POST':
        content = request.POST['content']
        Post.objects.create(user=request.user, content=content)
        return redirect('home')
    return render(request, 'create_post.html')

# 💬 Add Comment
@login_required
def add_comment(request, post_id):
    if request.method == 'POST':
        text = request.POST['text']
        post = Post.objects.get(id=post_id)
        Comment.objects.create(post=post, user=request.user, text=text)
        return redirect('home')

# ❤️ Like/Unlike Post
@login_required
def toggle_like(request, post_id):
    post = Post.objects.get(id=post_id)
    like, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created:
        like.delete()  # Unlike
    return redirect('home')

# 🔁 Follow/Unfollow User
@login_required
def toggle_follow(request, user_id):
    target_user = User.objects.get(id=user_id)
    is_following = Follower.objects.filter(user=target_user, follower=request.user).exists()
    if is_following:
        Follower.objects.filter(user=target_user, follower=request.user).delete()
    else:
        Follower.objects.create(user=target_user, follower=request.user)
    return redirect('home')

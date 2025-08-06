from django.db import models
from django.contrib.auth.models import User

# ✍️ Post Model
class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}'s Post"

# 💬 Comment Model
class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.user.username}"

# ❤️ Like Model
class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username} likes Post {self.post.id}"

# 🔁 Follower Model
class Follower(models.Model):
    user = models.ForeignKey(User, related_name="following", on_delete=models.CASCADE)  # Who is being followed
    follower = models.ForeignKey(User, related_name="followers", on_delete=models.CASCADE)  # Who follows

    def __str__(self):
        return f"{self.follower.username} follows {self.user.username}"

from celery import shared_task
from django.utils import timezone
from .models import Post

@shared_task
def publish_post(post_id):
    try:
        post = Post.objects.get(id=post_id)
        if not post.published_at:
            post.published_at = timezone.now()
            post.save()
            return f"Post {post_id} published"
        return f"Post {post_id} already published"
    except Post.DoesNotExist:
        return f"Post {post_id} not found"

from rest_framework import generics, permissions
from .models import Post
from .serializers import PostSerializer, CommentSerializer


class PostCreateListView(generics.ListCreateAPIView):
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer

    # შექმნა მხოლოდ ავტორიზებული მომხმარებლებისთვის
    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.IsAuthenticated()]  # აქ უნდა იყოს () რათა კლასის ინსტანსი
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
class CommentCreateView(generics.CreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        post_id = self.kwargs.get('post_id')
        serializer.save(user=self.request.user, post_id=post_id)
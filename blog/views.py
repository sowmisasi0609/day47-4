from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Post, Category
from .serializers import PostSerializer, CategorySerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.prefetch_related('categories').all()
    serializer_class = PostSerializer

    # Custom endpoint --> POST /posts/<id>/add_category/
    @action(detail=True, methods=['post'])
    def add_category(self, request, pk=None):
        post = self.get_object()
        category_id = request.data.get("category_id")

        if not category_id:
            return Response({"error": "category_id is required"}, status=400)

        try:
            category = Category.objects.get(id=category_id)
            post.categories.add(category)
            return Response({"message": "Category added!"})
        except Category.DoesNotExist:
            return Response({"error": "Category not found"}, status=404)

    # Custom endpoint --> POST /posts/<id>/remove_category/
    @action(detail=True, methods=['post'])
    def remove_category(self, request, pk=None):
        post = self.get_object()
        category_id = request.data.get("category_id")

        try:
            category = Category.objects.get(id=category_id)
            post.categories.remove(category)
            return Response({"message": "Category removed!"})
        except Category.DoesNotExist:
            return Response({"error": "Category not found"}, status=404)


from rest_framework import serializers
from .models import Post, Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']


class PostSerializer(serializers.ModelSerializer):
    # Show category names when retrieving
    categories = serializers.StringRelatedField(many=True, read_only=True)

    # Accept category IDs when creating or updating
    category_ids = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        many=True,
        write_only=True
    )

    class Meta:
        model = Post
        fields = [
            'id', 'title', 'content', 'publish_date',
            'categories', 'category_ids'
        ]

    def create(self, validated_data):
        category_ids = validated_data.pop('category_ids')
        post = Post.objects.create(**validated_data)
        post.categories.set(category_ids)
        return post

    def update(self, instance, validated_data):
        if "category_ids" in validated_data:
            category_ids = validated_data.pop("category_ids")
            instance.categories.set(category_ids)
        return super().update(instance, validated_data)

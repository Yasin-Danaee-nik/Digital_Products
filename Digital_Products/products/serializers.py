#REST FRAMEwORK
from rest_framework import serializers

#MODELS
from .models import Category, Product, File



class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['title', 'desription', 'avatar']


class FileSerializers(serializers.ModelSerializer):
    class Meta():
        model = File
        fields = ['title', 'file']


class ProductSerializers(serializers.ModelSerializer):
    categories = CategorySerializers(many = True)

    class Meta():
        model = Product
        fields = ['title', 'desription', 'avatar', 'categories']
from rest_framework import serializers
from product import models

class DiscountedProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.DiscountedProduct
        fields = ['id', 'image_ru', 'product']  # image_uz olib tashlandi, chunki models.py da faqat image_ru bor

class ProductsSerializer(serializers.ModelSerializer):
    main_category = serializers.SerializerMethodField(method_name='get_main_category')
    sub_category = serializers.SerializerMethodField(method_name='get_sub_category')
    category = serializers.SerializerMethodField(method_name='get_category')
    category_sub_category = serializers.SerializerMethodField(method_name='get_category_sub_category')
    fifth_category = serializers.SerializerMethodField(method_name='get_fifth_category')

    class Meta:
        model = models.Product
        fields = [
            'id', 'image', 'name', 'price', 'item', 'price_type', 'main_category', 'sub_category', 'category',
            'category_sub_category', 'fifth_category',
        ]  # Takroriy 'name' olib tashlandi

    def get_main_category(self, obj):
        return obj.main_category.name if obj.main_category else "Другое"

    def get_sub_category(self, obj):
        return obj.sub_category.name if obj.sub_category else None

    def get_category(self, obj):
        return obj.category.name if obj.category else None

    def get_category_sub_category(self, obj):
        return obj.category_sub_category.name if obj.category_sub_category else None

    def get_fifth_category(self, obj):
        return obj.fifth_category.name if obj.fifth_category else None

class FifthCategorySerializer(serializers.ModelSerializer):
    category_number = serializers.SerializerMethodField(method_name='get_category_number')

    class Meta:
        model = models.FifthCategory
        fields = ['id', 'name', 'image', 'category_number']

    def get_category_number(self, obj):
        return 5

class CategorySubCategorySerializer(serializers.ModelSerializer):
    category_number = serializers.SerializerMethodField(method_name='get_category_number')
    fifth_category = serializers.SerializerMethodField(method_name='get_sub_category')

    class Meta:
        model = models.Category
        fields = ['id', 'name', 'image', 'category_number', 'fifth_category']

    def get_category_number(self, obj):
        return 4

    def get_sub_category(self, obj):
        return FifthCategorySerializer(obj.fifth_category, many=True).data if obj.fifth_category else None  # fifth_categroy → fifth_category

class ProductCategorySerializer(serializers.ModelSerializer):
    sub_category = serializers.SerializerMethodField(method_name='get_sub_category')
    category_number = serializers.SerializerMethodField(method_name='get_category_number')

    class Meta:
        model = models.ProductCategory
        fields = ['id', 'name', 'category_number', 'image', 'sub_category']

    def get_sub_category(self, obj):
        return CategorySubCategorySerializer(obj.categories, many=True).data

    def get_category_number(self, obj):
        return 3

class ProductMediasSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.ProductMedia
        fields = ['id', 'media']

class ProductInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.ProductInfo
        fields = ['id', 'name', 'text']

class ProductSerializer(serializers.ModelSerializer):
    infos = serializers.SerializerMethodField(method_name='get_infos')
    medias = serializers.SerializerMethodField(method_name='get_medias')
    main_category = serializers.SerializerMethodField(method_name='get_main_category')
    sub_category = serializers.SerializerMethodField(method_name='get_sub_category')
    category = serializers.SerializerMethodField(method_name='get_category')
    category_sub_category = serializers.SerializerMethodField(method_name='get_category_sub_category')
    fifth_category = serializers.SerializerMethodField(method_name='get_fifth_category')

    class Meta:
        model = models.Product
        fields = [
            'id', 'name', 'description', 'quantity_left', 'price', 'price_type', 'item', 'image', 'infos', 'medias',
            'main_category', 'sub_category', 'category', 'category_sub_category', 'fifth_category',
        ]

    def get_medias(self, obj):
        return ProductMediasSerializer(obj.medias, many=True).data

    def get_infos(self, obj):
        return ProductInfoSerializer(obj.product_infos, many=True).data if obj.product_infos else None

    def get_main_category(self, obj):
        return {"id": obj.main_category.id, "name": obj.main_category.name} if obj.main_category else {"id": 24, "name": "Другое"}

    def get_sub_category(self, obj):
        return {"id": obj.sub_category.id, "name": obj.sub_category.name} if obj.sub_category else {"id": 59, "name": "Другое"}

    def get_category(self, obj):
        return {"id": obj.category.id, "name": obj.category.name} if obj.category else None

    def get_category_sub_category(self, obj):
        return {"id": obj.category_sub_category.id, "name": obj.category_sub_category.name} if obj.category_sub_category else None

    def get_fifth_category(self, obj):
        return {"id": obj.fifth_category.id, "name": obj.fifth_category.name} if obj.fifth_category else None

class CategorySerializer(serializers.ModelSerializer):
    products = serializers.SerializerMethodField(method_name='get_products')

    class Meta:
        model = models.ProductCategory
        fields = ['id', 'name', 'products']

    def get_products(self, obj):
        products = models.Product.objects.filter(category=obj)
        return ProductsSerializer(products, many=True).data

class SubCategorySerializer(serializers.ModelSerializer):
    products = serializers.SerializerMethodField(method_name='get_products')
    categories = serializers.SerializerMethodField(method_name='get_categories')

    class Meta:
        model = models.SubCategory
        fields = ['id', 'name', 'products', 'categories']

    def get_products(self, obj):
        products = models.Product.objects.filter(sub_category=obj)
        return ProductsSerializer(products, many=True).data

    def get_categories(self, obj):
        categories = models.ProductCategory.objects.filter(sub_category=obj)
        return CategorySerializer(categories, many=True).data

class MainCategorySerializer(serializers.ModelSerializer):
    products = serializers.SerializerMethodField(method_name='get_products')
    categories = serializers.SerializerMethodField(method_name='get_categories')

    class Meta:
        model = models.MainCategory
        fields = ['id', 'name', 'categories', 'products']

    def get_categories(self, obj):
        categories = models.SubCategory.objects.filter(main_category=obj)
        return SubCategorySerializer(categories, many=True).data

    def get_products(self, obj):
        products = models.Product.objects.filter(main_category=obj).exclude(image='')
        return ProductsSerializer(products, many=True).data

class SubCategoryListSerializer(serializers.ModelSerializer):
    categories = serializers.SerializerMethodField(method_name='get_categories')
    category_number = serializers.SerializerMethodField(method_name='get_category_number')

    class Meta:
        model = models.SubCategory
        fields = ['id', 'name', 'category_number', 'categories', 'image']

    def get_categories(self, obj):
        return ProductCategorySerializer(obj.product_categories, many=True).data

    def get_category_number(self, obj):
        return 2

class CategoriesListSerializer(serializers.ModelSerializer):
    sub_categories = serializers.SerializerMethodField(method_name='get_sub_categories')
    category_number = serializers.SerializerMethodField(method_name='get_category_number')

    class Meta:
        model = models.MainCategory
        fields = ['id', 'name', 'category_number', 'sub_categories', 'image']

    def get_sub_categories(self, obj):
        if obj.name == "Другое":  # Agar "Другое" bo'lsa, mahsulotlarni qaytar
            products = models.Product.objects.filter(main_category=obj)
            return [
                {
                    "id": product.id,
                    "name": product.name,
                    "category_number": 1,  # MainCategory o‘rniga 1
                    "categories": [],      # SubCategory bo‘sh
                    "image": product.image.url if product.image else None
                }
                for product in products
            ]
        else:  # Aks holda, odatiy subkategoriyalarni qaytar
            categories = models.SubCategory.objects.filter(main_category=obj)
            return SubCategoryListSerializer(categories, many=True).data

    def get_category_number(self, obj):
        return 1


class FilterCategoryIdSerializer(serializers.Serializer):  # SerializerMethodField → Serializer
    main_category_id = serializers.IntegerField(required=False)
    sub_category_id = serializers.IntegerField(required=False)
    sub_sub_category_id = serializers.IntegerField(required=False)
    category_id = serializers.IntegerField(required=False)

class SearchSerializer(serializers.Serializer):
    search = serializers.CharField(required=True)

class MainCategorySearchSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.MainCategory
        fields = ['id', 'name']

class SubCategorySearchSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.SubCategory
        fields = ['id', 'name']

class ProductCategorySearchSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.ProductCategory
        fields = ['id', 'name']

class CategorySearchSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Category
        fields = ['id', 'name']
from django.contrib import admin
from django import forms
from product.models import MainCategory, SubCategory, ProductCategory, Category, FifthCategory, Product, ProductInfo, ProductMedia, DiscountedProduct

class ProductAdminForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Barcha maydonlarni ixtiyoriy qilish
        self.fields['main_category'].required = False
        self.fields['sub_category'].required = False
        self.fields['category'].required = False
        self.fields['category_sub_category'].required = False
        self.fields['fifth_category'].required = False

        # SubCategory ni MainCategory ga bog'liq holda filtrlaydi
        if 'main_category' in self.data:
            try:
                main_category_id = int(self.data.get('main_category'))
                self.fields['sub_category'].queryset = SubCategory.objects.filter(main_category_id=main_category_id)
            except (ValueError, TypeError):
                self.fields['sub_category'].queryset = SubCategory.objects.all()
        elif self.instance.pk and self.instance.main_category:
            self.fields['sub_category'].queryset = SubCategory.objects.filter(main_category_id=self.instance.main_category.id)
        else:
            self.fields['sub_category'].queryset = SubCategory.objects.all()

        # ProductCategory ni SubCategory ga bog'liq holda filtrlaydi
        if 'sub_category' in self.data:
            try:
                sub_category_id = int(self.data.get('sub_category'))
                self.fields['category'].queryset = ProductCategory.objects.filter(sub_category_id=sub_category_id)
            except (ValueError, TypeError):
                self.fields['category'].queryset = ProductCategory.objects.all()
        elif self.instance.pk and self.instance.sub_category:
            self.fields['category'].queryset = ProductCategory.objects.filter(sub_category_id=self.instance.sub_category.id)
        else:
            self.fields['category'].queryset = ProductCategory.objects.all()

        # Category ni ProductCategory ga bog'liq holda filtrlaydi
        if 'category' in self.data:
            try:
                category_id = int(self.data.get('category'))
                self.fields['category_sub_category'].queryset = Category.objects.filter(product_category_id=category_id)
            except (ValueError, TypeError):
                self.fields['category_sub_category'].queryset = Category.objects.all()
        elif self.instance.pk and self.instance.category:
            self.fields['category_sub_category'].queryset = Category.objects.filter(product_category_id=self.instance.category.id)
        else:
            self.fields['category_sub_category'].queryset = Category.objects.all()

        # FifthCategory ni Category ga bog'liq holda filtrlaydi
        if 'category_sub_category' in self.data:
            try:
                category_sub_category_id = int(self.data.get('category_sub_category'))
                self.fields['fifth_category'].queryset = FifthCategory.objects.filter(category_id=category_sub_category_id)
            except (ValueError, TypeError):
                self.fields['fifth_category'].queryset = FifthCategory.objects.all()
        elif self.instance.pk and self.instance.category_sub_category:
            self.fields['fifth_category'].queryset = FifthCategory.objects.filter(category_id=self.instance.category_sub_category.id)
        else:
            self.fields['fifth_category'].queryset = FifthCategory.objects.all()

class ProductAdmin(admin.ModelAdmin):
    form = ProductAdminForm
    list_display = ('id', 'name', 'main_category', 'sub_category', 'category', 'category_sub_category', 'fifth_category', 'price')
    list_filter = ('main_category', 'sub_category', 'category', 'category_sub_category', 'fifth_category')
    search_fields = ('name', 'item')
    raw_id_fields = ('main_category', 'sub_category', 'category', 'category_sub_category', 'fifth_category')

@admin.register(MainCategory)
class MainCategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'main_category')
    list_filter = ('main_category',)
    search_fields = ('name',)

@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'sub_category')
    list_filter = ('sub_category',)
    search_fields = ('name',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'product_category')
    list_filter = ('product_category',)
    search_fields = ('name',)

@admin.register(FifthCategory)
class FifthCategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category')
    list_filter = ('category',)
    search_fields = ('name',)

@admin.register(ProductInfo)
class ProductInfoAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'product')
    search_fields = ('name', 'product__name')

@admin.register(ProductMedia)
class ProductMediaAdmin(admin.ModelAdmin):
    list_display = ('id', 'product')
    search_fields = ('product__name',)

@admin.register(DiscountedProduct)
class DiscountedProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'product')
    search_fields = ('product__name',)

admin.site.register(Product, ProductAdmin)
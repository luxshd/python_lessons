from django.contrib import admin

from store.models import Book, Category

# Register your models here.
# admin.site.register(Book)
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'author',
        'price',
        'category',
        'stock',
        'availability',
        'created_at',
        'updated_at',
    )

    # Отображение доступности по остаткам и вкл/выкл товара.
    @admin.display(
        boolean=True,
        description='available'
    )
    def availability(self, obj):
        return obj.stock > 0

    list_display_links = ('title',)

    # Поиск
    search_fields = ('title', 'author', 'description')

    # Сайдбар с фильтром
    list_filter = ('category', 'stock', 'price')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at', 'updated_at')

    search_fields = ('name',)

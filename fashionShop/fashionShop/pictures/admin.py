from django.contrib import admin
from django.utils.html import format_html

from fashionShop.pictures.models import Picture, DraftPicture


@admin.register(Picture)
class PictureAdmin(admin.ModelAdmin):
    list_display = ['item__item_number', 'image_preview']
    search_fields = ['item__item_number']

    def image_preview(self, obj):
        if obj.image_r2:
            return format_html('<img src="{}" width="100" style="height:auto;"/>', obj.image_url)
        return 'No image'

    image_preview.short_description = 'Preview'

    def r2_status(self, obj):
        return '✅' if obj.image_r2 else '❌'

    r2_status.short_description = 'R2'


class PictureInline(admin.TabularInline):
    model = Picture
    can_delete = True
    extra = 1
    fields = ['image_r2', 'image_preview', 'is_main', 'is_detail', 'description_bg', 'description_en']
    readonly_fields = ['image_preview', 'created_at']

    def image_preview(self, obj):
        if obj.image_r2:
            return format_html('<img src="{}" width="100" style="height:auto;"/>', obj.image_url)
        return 'No image'

    image_preview.short_description = 'Preview'


@admin.register(DraftPicture)
class DraftPictureAdmin(admin.ModelAdmin):
    list_display = ['draft_item__item_number', 'image_preview']
    search_fields = ['draft_item__item_number']

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" style="height:auto;"/>', obj.image.url)
        return 'No image'

    image_preview.short_description = 'Preview'


class DraftPictureInline(admin.TabularInline):
    model = DraftPicture
    can_delete = True
    extra = 1
    fields = ['image', 'image_preview', 'is_main', 'is_detail', 'description_bg', 'description_en']
    readonly_fields = ['image_preview', 'created_at']

    def image_preview(self, obj):

        return format_html('<img src="{}" width="100" style="height:auto;"/>', obj.image.url)


    image_preview.short_description = 'Preview'
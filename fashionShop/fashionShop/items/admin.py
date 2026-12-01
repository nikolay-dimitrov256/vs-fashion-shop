import time
from pprint import pprint

from django.contrib import admin, messages
from admin_extra_buttons.api import ExtraButtonsMixin, button, confirm_action, link, view
from admin_extra_buttons.utils import HttpResponseRedirectToReferrer
import requests

from fashionShop.items.models import Item, Category, SubCategory, Style, Size, Stock, ColorGroup, Pattern, \
    ItemCollection, DraftItem
from fashionShop.items.tasks import load_items_from_bisoft
from fashionShop.items.utils import parse_and_save_items, update_prices_and_stock, make_set_collection_action
from fashionShop.pictures.admin import PictureInline, DraftPictureInline


class StockInline(admin.TabularInline):
    model = Stock
    fields = ['size', 'translated_size', 'quantity']
    ordering = ['size__size']
    # readonly_fields = ['size']
    can_delete = False


@admin.register(Item)
class ItemAdmin(ExtraButtonsMixin, admin.ModelAdmin):
    list_display = ['item_number', 'name', 'collection', 'price', 'price_bgn', 'discount_price', 'discount_price_bgn']
    list_filter = ['category', 'style', 'color_group']
    ordering = ['item_number']
    inlines = [PictureInline, StockInline]
    readonly_fields = ['created_at']
    search_fields = ['item_number', 'name']

    def get_actions(self, request):
        actions = super().get_actions(request)

        for collection in ItemCollection.objects.all():
            func = make_set_collection_action(collection)
            actions[func.__name__] = (func, func.__name__, func.__doc__)

        return actions

    @button(visible=lambda self: self.context["request"].user.is_superuser,
            change_form=True,
            html_attrs={'style': 'background-color:#88FF88;color:black'})
    def load_items(self, request):
        start = time.time()

        load_items_from_bisoft()

        end = time.time()
        self.message_user(request, f'The operation took {end - start} seconds')

        # Optional: returns HttpResponse
        return HttpResponseRedirectToReferrer(request)

    @button(visible=lambda self: self.context["request"].user.is_superuser,
            change_form=True,
            html_attrs={'style': 'background-color:#88FF88;color:black'})
    def load_pants(self, request):
        start = time.time()

        load_items_from_bisoft(category='pants')

        end = time.time()
        self.message_user(request, f'The operation took {end - start} seconds')

        # Optional: returns HttpResponse
        return HttpResponseRedirectToReferrer(request)

    @button(visible=lambda self: self.context["request"].user.is_superuser,
            change_form=True,
            html_attrs={'style': 'background-color:#88FF88;color:black'})
    def load_skirts(self, request):
        start = time.time()

        load_items_from_bisoft(category='skirts')

        end = time.time()
        self.message_user(request, f'The operation took {end - start} seconds')

        # Optional: returns HttpResponse
        return HttpResponseRedirectToReferrer(request)

    @button(visible=lambda self: self.context["request"].user.is_superuser,
            change_form=True,
            html_attrs={'style': 'background-color:#88FF88;color:black'})
    def load_shirts(self, request):
        start = time.time()

        load_items_from_bisoft(category='shirts')

        end = time.time()
        self.message_user(request, f'The operation took {end - start} seconds')

        # Optional: returns HttpResponse
        return HttpResponseRedirectToReferrer(request)

    @button(visible=lambda self: self.context["request"].user.is_superuser,
            change_form=True,
            html_attrs={'style': 'background-color:#88FF88;color:black'})
    def load_blouses(self, request):
        start = time.time()

        load_items_from_bisoft(category='blouses')

        end = time.time()
        self.message_user(request, f'The operation took {end - start} seconds')

        # Optional: returns HttpResponse
        return HttpResponseRedirectToReferrer(request)

    @button(visible=lambda self: self.context["request"].user.is_superuser,
            change_form=True,
            html_attrs={'style': 'background-color:#88FF88;color:black'})
    def load_blazers(self, request):
        start = time.time()

        load_items_from_bisoft(category='blazers')

        end = time.time()
        self.message_user(request, f'The operation took {end - start} seconds')

        # Optional: returns HttpResponse
        return HttpResponseRedirectToReferrer(request)

    @button(visible=lambda self: self.context["request"].user.is_superuser,
            change_form=True,
            html_attrs={'style': 'background-color:#88FF88;color:black'})
    def load_dresses(self, request):
        start = time.time()

        load_items_from_bisoft(category='dresses')

        end = time.time()
        self.message_user(request, f'The operation took {end - start} seconds')

        # Optional: returns HttpResponse
        return HttpResponseRedirectToReferrer(request)

    @button(visible=lambda self: self.context["request"].user.is_superuser,
            change_form=True,
            html_attrs={'style': 'background-color:#88FF88;color:black'})
    def load_vests(self, request):
        start = time.time()

        load_items_from_bisoft(category='vests')

        end = time.time()
        self.message_user(request, f'The operation took {end - start} seconds')

        # Optional: returns HttpResponse
        return HttpResponseRedirectToReferrer(request)

    @button(visible=lambda self: self.context["request"].user.is_superuser,
            change_form=True,
            html_attrs={'style': 'background-color:#88FF88;color:black'})
    def load_tunics(self, request):
        start = time.time()

        load_items_from_bisoft(category='tunics')

        end = time.time()
        self.message_user(request, f'The operation took {end - start} seconds')

        # Optional: returns HttpResponse
        return HttpResponseRedirectToReferrer(request)

    @button(visible=lambda self: self.context["request"].user.is_superuser,
            change_form=True,
            html_attrs={'style': 'background-color:#88FF88;color:black'})
    def load_coats(self, request):
        start = time.time()

        load_items_from_bisoft(category='coats')

        end = time.time()
        self.message_user(request, f'The operation took {end - start} seconds')

        # Optional: returns HttpResponse
        return HttpResponseRedirectToReferrer(request)

    @button(visible=lambda self: self.context["request"].user.is_superuser,
            change_form=True,
            html_attrs={'style': 'background-color:#88FF88;color:black'})
    def load_jackets(self, request):
        start = time.time()

        load_items_from_bisoft(category='jackets')

        end = time.time()
        self.message_user(request, f'The operation took {end - start} seconds')

        # Optional: returns HttpResponse
        return HttpResponseRedirectToReferrer(request)

    @button(visible=lambda self: self.context["request"].user.is_superuser,
            change_form=True,
            html_attrs={'style': 'background-color:#88FF88;color:black'})
    def load_suits(self, request):
        start = time.time()

        load_items_from_bisoft(category='suits')

        end = time.time()
        self.message_user(request, f'The operation took {end - start} seconds')

        # Optional: returns HttpResponse
        return HttpResponseRedirectToReferrer(request)

    @button(visible=lambda self: self.context["request"].user.is_superuser,
            change_form=True,
            html_attrs={'style': 'background-color:#88FF88;color:black'})
    def load_underwear(self, request):
        start = time.time()

        load_items_from_bisoft(category='underwear')

        end = time.time()
        self.message_user(request, f'The operation took {end - start} seconds')

        # Optional: returns HttpResponse
        return HttpResponseRedirectToReferrer(request)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    pass


@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    pass


@admin.register(Style)
class StyleAdmin(admin.ModelAdmin):
    pass


@admin.register(Size)
class SizeAdmin(admin.ModelAdmin):
    pass


@admin.register(ColorGroup)
class ColorGroupAdmin(admin.ModelAdmin):
    pass


@admin.register(Pattern)
class PatternAdmin(admin.ModelAdmin):
    pass


@admin.register(ItemCollection)
class ItemCollectionAdmin(admin.ModelAdmin):
    list_display = ['name', 'position']


@admin.register(DraftItem)
class DraftItemAdmin(ExtraButtonsMixin, admin.ModelAdmin):
    change_form_template = 'admin/draft_item_change_form.html'
    list_display = ['item_number', 'name', 'is_published']
    inlines = [DraftPictureInline]

    def save_model(self, request, obj, form, change):
        if '_save_and_publish' in request.POST:
            self.publish_item(obj)
            obj.is_published = True
        super().save_model(request, obj, form, change)

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)

        if '_save_and_publish' in request.POST:
            self.publish_item_relations(form.instance)

    @staticmethod
    def publish_item(draft_item: DraftItem) -> Item:
        item, created = Item.objects.get_or_create(pk=draft_item.pk)

        item.name_bg = draft_item.name_bg
        item.name_en = draft_item.name_en
        item.description_bg = draft_item.description_bg
        item.description_en = draft_item.description_en
        item.additional_info_bg = draft_item.additional_info_bg
        item.additional_info_en = draft_item.additional_info_en
        item.price = draft_item.price
        item.discount_price = draft_item.discount_price
        item.black_percent = draft_item.black_percent
        item.content_bg = draft_item.content_bg
        item.content_en = draft_item.content_en
        item.starting_size = draft_item.starting_size
        item.is_new = draft_item.is_new
        item.category = draft_item.category
        item.sub_category = draft_item.sub_category
        item.pattern = draft_item.pattern
        item.color_group = draft_item.color_group
        item.collection = draft_item.collection

        item.save()

        return item

    @staticmethod
    def publish_item_relations(draft_item: DraftItem) -> Item:
        item, created = Item.objects.get_or_create(pk=draft_item.pk)

        item.linked_items.add(*draft_item.linked_items.all())
        item.style.set(draft_item.style.all())

        return item

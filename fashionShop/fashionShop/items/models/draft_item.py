from django.db import models
from django.utils.translation import gettext_lazy as _

from fashionShop.items.models import Category, SubCategory, Pattern, ColorGroup, ItemCollection, Style, Item


class DraftItem(models.Model):
    item_number = models.IntegerField(
        _('item number'),
        primary_key=True,
    )

    name = models.CharField(
        _('name'),
        max_length=100,
        blank=True,
    )

    description = models.TextField(
        _('description'),
        null=True,
        blank=True,
    )

    additional_info = models.TextField(
        _('additional information'),
        null=True,
        blank=True,
    )

    price = models.DecimalField(
        _('price'),
        max_digits=10,
        decimal_places=2,
        default=0,
    )

    discount_price = models.DecimalField(
        _('discount price'),
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )

    black_percent = models.SmallIntegerField(
        _('black percent'),
        default=5,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    content = models.CharField(
        _('content'),
        max_length=100,
        null=True,
        blank=True,
    )

    # This is for BiSoft integration and reports. It's not used for any internal logic.
    starting_size = models.CharField(
        max_length=5,
        default='40'
    )

    is_new = models.BooleanField(
        default=False,
    )

    category = models.ForeignKey(
        verbose_name=_('category'),
        to=Category,
        on_delete=models.SET_NULL,
        related_name='draft_items',
        null=True,
        blank=True,
    )

    sub_category = models.ForeignKey(
        verbose_name=_('subcategory'),
        to=SubCategory,
        on_delete=models.SET_NULL,
        related_name='draft_items',
        null=True,
        blank=True,
    )

    pattern = models.ForeignKey(
        verbose_name=_('pattern'),
        to=Pattern,
        on_delete=models.SET_NULL,
        related_name='draft_items',
        null=True,
        blank=True,
    )

    color_group = models.ForeignKey(
        verbose_name=_('color group'),
        to=ColorGroup,
        on_delete=models.SET_NULL,
        related_name='draft_items',
        null=True,
        blank=True,
    )

    collection = models.ForeignKey(
        verbose_name=_('collection'),
        to=ItemCollection,
        on_delete=models.SET_NULL,
        related_name='draft_items',
        null=True,
        blank=True,
    )

    linked_items = models.ManyToManyField(
        verbose_name=_('linked items'),
        to=Item,
        blank=True,
    )

    style = models.ManyToManyField(
        verbose_name=_('style'),
        to=Style,
        related_name='draft_items',
        blank=True,
    )

    is_published = models.BooleanField(
        verbose_name=_('published'),
        default=False,
    )

    def __str__(self):
        return str(self.pk)

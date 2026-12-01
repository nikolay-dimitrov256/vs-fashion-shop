from modeltranslation.translator import register, TranslationOptions

from fashionShop.pictures.models import Picture, DraftPicture


@register(Picture)
class PictureTranslationOptions(TranslationOptions):
    fields = ['description']


@register(DraftPicture)
class PictureTranslationOptions(TranslationOptions):
    fields = ['description']
from .models import UserProfile, City, Rules, Amenity, Property, Review
from modeltranslation.translator import TranslationOptions,register

@register(UserProfile)
class UserProfileTranslationOptions(TranslationOptions):
    fields = ('first_name','last_name','username',)

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Rules)
class RulesTranslationOptions(TranslationOptions):
    fields = ('rule_name',)

@register(Amenity)
class AmenityTranslationOptions(TranslationOptions):
    fields = ('name',)

@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('title','description','bedrooms','bathrooms')

@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment',)



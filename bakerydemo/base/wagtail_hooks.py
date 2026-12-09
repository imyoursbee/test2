from wagtail.snippets.models import register_snippet
from wagtail.snippets.views.snippets import SnippetViewSet, SnippetViewSetGroup

from bakerydemo.breads.models import Country, BreadIngredient, BreadType
from bakerydemo.base.models import People, FooterText

'''
Wagtail 6.0 removed wagtail.contrib.modeladmin. The same admin menu groups
("Bread Categories", "Bakery Misc") are now built with snippet viewsets.
These models are registered here only (not with @register_snippet on the model),
so each model has exactly one admin registration.
'''


class BreadIngredientViewSet(SnippetViewSet):
    # These classes put various models into the custom "Bread Categories" menu item
    # rather than under the default Snippets section.
    model = BreadIngredient
    search_fields = ('name', )


class BreadTypeViewSet(SnippetViewSet):
    model = BreadType
    search_fields = ('title', )


class BreadCountryViewSet(SnippetViewSet):
    model = Country
    search_fields = ('title', )


class BreadMenuGroup(SnippetViewSetGroup):
    menu_label = 'Bread Categories'
    menu_icon = 'suitcase'
    menu_order = 200  # will put in 3rd place (000 being 1st, 100 2nd)
    items = (BreadIngredientViewSet, BreadTypeViewSet, BreadCountryViewSet)


class PeopleViewSet(SnippetViewSet):
    model = People
    menu_label = 'People'
    icon = 'group'
    list_display = ('first_name', 'last_name', 'job_title', 'thumb_image')
    list_filter = ('job_title', )
    search_fields = ('first_name', 'last_name', 'job_title')


class FooterTextViewSet(SnippetViewSet):
    model = FooterText
    search_fields = ('body',)


class BakeryMenuGroup(SnippetViewSetGroup):
    menu_label = 'Bakery Misc'
    menu_icon = 'cutlery'
    menu_order = 300  # will put in 4th place (000 being 1st, 100 2nd)
    items = (PeopleViewSet, FooterTextViewSet)


# When using a SnippetViewSetGroup class to group several SnippetViewSet classes together,
# you only need to register the group with Wagtail:
register_snippet(BreadMenuGroup)
register_snippet(BakeryMenuGroup)

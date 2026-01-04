
# Localization

## Table of Contents
* [Summary](#-summary)
* [Configuring languages](#️-configuring-languages)
* [Translating](#️-translating)

---

## Summary

This project supports localization by using the django-modeltranslation plugin and the Django’s built-in internationalization hooks.

Currently, the project is configured for the English, Spanish and Basque languages, and the website defaults to Spanish.

All the documentation is provided only in English.

## Configuring languages

To set up your own languages, you can alter the following values in `inigovalentin/inigovalentin.com/setting.py`:

```bash

# Set this to true to enable internationalization
USE_I18N  =  True

# Default language for the public website
# Use the ISO 3166-1 format (Region/Country)
LANGUAGE_CODE  =  'es-es'

# Available languages for the website and models.
# You can use the ISO 3166-1 format (Region/Country)
# or the ISO 639-1 format. (Language)
gettext  =  lambda  s: s
LANGUAGES  = (
  ('es', gettext('Castellano')),
  ('en', gettext('English')),
  ('eu', gettext('Euskara')),
)

# Default languages models.
# Use the same format as in the LANGUAGES tuple.
MODELTRANSLATION_DEFAULT_LANGUAGE  =  'es'
```
Note that changing any of the values for the models may make it necessary to reapply migrations.

## Translating

Only the main ap can be translated. To do so, from the `inigovalentin/main` directory, the `django-admin makemessages` can be used to extract all translatable strings for each language. For example, with the languages currently supported:

```bash
django-admin makemessages -l es
django-admin makemessages -l en
django-admin makemessages -l eu
```
Doing so will generate or update the `po` files under the `locale` directory in the main app (one for each language). Using a text editor, translations  can be reviewed or edited.

Once it's done, the translations must be compiled for Django to use. To do so, from the same directory, the following command will compile all the translations:

```bash
django-admin compilemessages
```


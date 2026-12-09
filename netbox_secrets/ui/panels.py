from django.utils.translation import gettext_lazy as _
from netbox.ui import attrs, panels


class SecretPanel(panels.ObjectAttributesPanel):
    title = _('Secret Attributes')

    assigned_object = attrs.RelatedObjectAttr('assigned_object', linkify=True)
    role = attrs.RelatedObjectAttr('role', linkify=True)
    name = attrs.TextAttr('name')
    description = attrs.TextAttr('description')
    secret_updated = attrs.DateTimeAttr('secret_updated', label=_('Secret updated'))
    secret_updated_by = attrs.RelatedObjectAttr('secret_updated_by', label=_('Secret updated by'))


class SecretDataViewPanel(panels.ObjectPanel):
    title = _('Secret Data')

    template_name = 'netbox_secrets/secret_data.html'

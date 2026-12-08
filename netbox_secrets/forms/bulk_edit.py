from django.utils.translation import gettext_lazy as _

from netbox.forms import (
    NestedGroupModelBulkEditForm,
    PrimaryModelBulkEditForm,
)
from users.models import Group
from utilities.forms.fields import DynamicModelChoiceField, DynamicModelMultipleChoiceField
from utilities.forms.rendering import FieldSet
from ..models import Secret, SecretRole

__all__ = [
    'SecretBulkEditForm',
    'SecretRoleBulkEditForm',
]


class SecretRoleBulkEditForm(NestedGroupModelBulkEditForm):
    parent = DynamicModelChoiceField(label=_('Parent'), queryset=SecretRole.objects.all(), required=False)
    add_groups = DynamicModelMultipleChoiceField(
        label=_('Add viewer groups'), queryset=Group.objects.all(), required=False
    )
    remove_groups = DynamicModelMultipleChoiceField(
        label=_('Remove viewer groups'), queryset=Group.objects.all(), required=False
    )

    model = SecretRole
    fieldsets = (
        FieldSet('parent', 'description', name=_('Secret Role')),
        FieldSet('add_groups', 'remove_groups', name=_('Viewer Groups')),
    )
    nullable_fields = ('parent', 'description', 'comments')

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        # Only superusers may change which groups can view a role's secrets.
        if user is not None and not user.is_superuser:
            self.fields['add_groups'].disabled = True
            self.fields['remove_groups'].disabled = True


class SecretBulkEditForm(PrimaryModelBulkEditForm):
    role = DynamicModelChoiceField(label=_('Group'), queryset=SecretRole.objects.all(), required=False)

    model = Secret
    fieldsets = (FieldSet('role', 'description'),)
    nullable_fields = 'description'

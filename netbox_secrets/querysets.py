from django.core.exceptions import PermissionDenied
from django.db.models import Q

from utilities.querysets import RestrictedQuerySet


class SecretQuerySet(RestrictedQuerySet):
    """QuerySet for Secret model with viewer-group-aware access control."""

    def restrict_by_viewer_group(self, user):
        """
        Exclude secrets whose role restricts access to specific viewer groups
        the given user is not a member of.

        Superusers are unaffected. A role with no viewer groups configured
        remains unrestricted (matches `SecretRole.user_can_view_secrets`).
        """
        if getattr(user, 'is_superuser', False):
            return self
        return self.filter(Q(role__groups__isnull=True) | Q(role__groups__in=user.groups.all())).distinct()


class UserKeyQuerySet(RestrictedQuerySet):
    """QuerySet for UserKey model with cryptographic safety guarantees."""

    def active(self):
        """Return keys with valid encrypted master key cipher."""
        return self.filter(master_key_cipher__isnull=False)

    def delete(self):
        """Prevent bulk deletion to protect master key availability.

        Raises:
            PermissionDenied: Always raised to prevent accidental bulk deletion.

        Note:
            Individual deletion via model.delete() is still permitted.
            This only blocks QuerySet.delete() to prevent catastrophic data loss.
        """
        raise PermissionDenied(
            "Bulk deletion disabled for UserKey to prevent master key loss. "
            "Delete individual keys via model instance or admin interface."
        )

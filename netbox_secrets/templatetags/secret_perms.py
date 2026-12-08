from django import template

register = template.Library()


@register.filter
def can_view_secret(secret, user):
    """
    Whether the given user may view (decrypt) this secret's plaintext value,
    per its role's configured viewer groups.
    """
    return secret.user_can_view(user)

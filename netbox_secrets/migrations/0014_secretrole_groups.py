from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('netbox_secrets', '0013_alter_owner_related_name'),
        ('users', '0016_default_ordering_indexes'),
    ]

    operations = [
        migrations.AddField(
            model_name='secretrole',
            name='groups',
            field=models.ManyToManyField(
                blank=True,
                help_text=(
                    "Only members of these groups may view (decrypt) secrets with this role. "
                    "Leave empty to allow any user with secret-view permission."
                ),
                related_name='viewer_secret_roles',
                to='users.group',
                verbose_name='Viewer Groups',
            ),
        ),
    ]

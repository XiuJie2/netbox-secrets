#!/bin/bash
# Deploy this fork into the git-managed NetBox at /opt/netbox (NetBox 4.7, branch netbox-4.7).
# Installed non-editable: the netbox service user cannot read /root.
set -e

cd /root/netbox-secrets
git pull
rm -rf build

cd /opt/netbox/netbox
source /opt/netbox/venv/bin/activate
pip install --force-reinstall --no-deps /root/netbox-secrets
python manage.py migrate netbox_secrets
python manage.py collectstatic --no-input
sudo systemctl restart netbox netbox-rq
systemctl status netbox netbox-rq --no-pager

#!/bin/bash
set -e

cd /opt/netbox-secrets
git pull

cd /opt/netbox/netbox
source /opt/netbox-4.6.2/venv/bin/activate
pip install -e /opt/netbox-secrets
python manage.py migrate netbox_secrets
python manage.py collectstatic --no-input
sudo systemctl restart netbox netbox-rq
systemctl status netbox netbox-rq

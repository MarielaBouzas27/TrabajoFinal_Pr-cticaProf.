#!/bin/bash

echo "Applying migrations..."
python manage.py makemigrations
python manage.py migrate

echo "Creating groups..."
python manage.py shell -c "
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from productos.models import Producto
from ventas.models import Venta, ItemVenta
from clientes.models import Cliente

groups = {
    'administradores': [],
    'stock': ['view_producto', 'add_producto', 'change_producto', 'delete_producto'],
    'ventas': ['view_cliente', 'add_cliente', 'change_cliente', 'delete_cliente',
               'view_venta', 'add_venta', 'change_venta', 'delete_venta']
}

for group_name, codenames in groups.items():
    group, _ = Group.objects.get_or_create(name=group_name)
    if codenames:
        for codename in codenames:
            try:
                permission = Permission.objects.get(codename=codename)
                group.permissions.add(permission)
            except:
                pass
"
echo "Cargando fixtures..."
python manage.py loaddata fixtures/initial_data.json
echo "Starting the server..."
exec "$@"
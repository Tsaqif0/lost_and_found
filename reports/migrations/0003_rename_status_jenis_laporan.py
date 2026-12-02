from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('reports', '0002_alter_barang_status'),
    ]

    operations = [
        migrations.RenameField(
            model_name='barang',
            old_name='status',
            new_name='jenis_laporan',
        ),
    ]
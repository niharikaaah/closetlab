# Fresh local-first schema for ClosetLab.
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="ClothingItem",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(default="New clothing item", max_length=100)),
                ("category", models.CharField(choices=[("top", "Top"), ("bottom", "Bottom"), ("shoes", "Shoes"), ("outerwear", "Outerwear"), ("accessory", "Accessory"), ("one_piece", "One piece")], default="top", max_length=20)),
                ("original_image", models.ImageField(upload_to="clothing/original/")),
                ("processed_image", models.ImageField(blank=True, null=True, upload_to="clothing/illustrated/")),
                ("wear_count", models.PositiveIntegerField(default=0)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="Outfit",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(default="Untitled outfit", max_length=100)),
                ("layout_data", models.JSONField(blank=True, default=list)),
                ("avatar_data", models.TextField(blank=True, default="")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["-created_at"]},
        ),
    ]

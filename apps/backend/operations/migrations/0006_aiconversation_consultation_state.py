from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("operations", "0005_aiproviderprofile_customertier_subscriptionplan_and_more")]

    operations = [
        migrations.AddField(
            model_name="aiconversation",
            name="consultation_state",
            field=models.JSONField(default=dict),
        )
    ]

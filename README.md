# مكتبة peewee_migrate للغة APL

مكتبة peewee_migrate للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `peewee_migrate`.

## التثبيت

```
عمار مكتبة تحميل peewee_migrate
```

أو من داخل مشروعك:

```apl
استورد peewee_migrate
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `peewee_migrate`، فلازم تكون متسطبة:

```
pip install peewee-migrate
```

## الكلمات اللي بتضيفها

**99 عنصراً عربياً** (الدوال: 85، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيوي_ميجرات_اوتو_أسقط_فهرس` | `peewee_migrate.auto.drop_index` | دالة |
| `بيوي_ميجرات_اوتو_أسقط_فيلدس` | `peewee_migrate.auto.drop_fields` | دالة |
| `بيوي_ميجرات_اوتو_أضف_فهرس` | `peewee_migrate.auto.add_index` | دالة |
| `بيوي_ميجرات_اوتو_إنشاء_فيلدس` | `peewee_migrate.auto.create_fields` | دالة |
| `بيوي_ميجرات_اوتو_إنشاء_موديل` | `peewee_migrate.auto.create_model` | دالة |
| `بيوي_ميجرات_اوتو_احذف_موديل` | `peewee_migrate.auto.remove_model` | دالة |
| `بيوي_ميجرات_اوتو_اريف_إلى_بارامس` | `peewee_migrate.auto.arrayf_to_params` | دالة |
| `بيوي_ميجرات_اوتو_تشانج_فيلدس` | `peewee_migrate.auto.change_fields` | دالة |
| `بيوي_ميجرات_اوتو_تشانج_نوت_نول` | `peewee_migrate.auto.change_not_null` | دالة |
| `بيوي_ميجرات_اوتو_جد_فيلد_نوع` | `peewee_migrate.auto.find_field_type` | دالة |
| `بيوي_ميجرات_اوتو_دتف_إلى_بارامس` | `peewee_migrate.auto.dtf_to_params` | دالة |
| `بيوي_ميجرات_اوتو_ديف_كثير` | `peewee_migrate.auto.diff_many` | دالة |
| `بيوي_ميجرات_اوتو_ديف_موديل` | `peewee_migrate.auto.diff_model` | دالة |
| `بيوي_ميجرات_اوتو_ديف_موديل_فيلدس` | `peewee_migrate.auto.diff_model_fields` | دالة |
| `بيوي_ميجرات_اوتو_ديف_موديل_ينديكسيس` | `peewee_migrate.auto.diff_model_indexes` | دالة |
| `بيوي_ميجرات_اوتو_فك_إلى_بارامس` | `peewee_migrate.auto.fk_to_params` | دالة |
| `بيوي_ميجرات_اوتو_فيلد_إلى_كود` | `peewee_migrate.auto.field_to_code` | دالة |
| `بيوي_ميجرات_اوتو_كولومن` | `peewee_migrate.auto.Column` | دالة |
| `بيوي_ميجرات_اوتو_كولومن_جلب_فيلد` | `peewee_migrate.auto.Column.get_field` | دالة |
| `بيوي_ميجرات_اوتو_كولومن_جلب_فيلد_باراميتيرس` | `peewee_migrate.auto.Column.get_field_parameters` | دالة |
| `بيوي_ميجرات_اوتو_كومبار_فيلدس` | `peewee_migrate.auto.compare_fields` | دالة |
| `بيوي_ميجرات_اوتو_كونسترينتس_إلى_كود` | `peewee_migrate.auto.constraints_to_code` | دالة |
| `بيوي_ميجرات_اوتو_موديل_إلى_كود` | `peewee_migrate.auto.model_to_code` | دالة |
| `بيوي_ميجرات_راوتير_أساس_راوتير` | `peewee_migrate.router.BaseRouter` | دالة |
| `بيوي_ميجرات_راوتير_أساس_راوتير_إنشاء` | `peewee_migrate.router.BaseRouter.create` | دالة |
| `بيوي_ميجرات_راوتير_أساس_راوتير_اقرأ` | `peewee_migrate.router.BaseRouter.read` | دالة |
| `بيوي_ميجرات_راوتير_أساس_راوتير_امسح` | `peewee_migrate.router.BaseRouter.clear` | دالة |
| `بيوي_ميجرات_راوتير_أساس_راوتير_رولباك` | `peewee_migrate.router.BaseRouter.rollback` | دالة |
| `بيوي_ميجرات_راوتير_أساس_راوتير_شغّل` | `peewee_migrate.router.BaseRouter.run` | دالة |
| `بيوي_ميجرات_راوتير_أساس_راوتير_شغّل_واحد` | `peewee_migrate.router.BaseRouter.run_one` | دالة |
| `بيوي_ميجرات_راوتير_أساس_راوتير_كومبيل` | `peewee_migrate.router.BaseRouter.compile` | دالة |
| `بيوي_ميجرات_راوتير_أساس_راوتير_موديل` | `peewee_migrate.router.BaseRouter.model` | دالة |
| `بيوي_ميجرات_راوتير_أساس_راوتير_ميجراتور` | `peewee_migrate.router.BaseRouter.migrator` | دالة |
| `بيوي_ميجرات_راوتير_أساس_راوتير_ميرج` | `peewee_migrate.router.BaseRouter.merge` | دالة |
| `بيوي_ميجرات_راوتير_حمّل_موديلس` | `peewee_migrate.router.load_models` | دالة |
| `بيوي_ميجرات_راوتير_راوتير` | `peewee_migrate.router.Router` | دالة |
| `بيوي_ميجرات_راوتير_راوتير_اقرأ` | `peewee_migrate.router.Router.read` | دالة |
| `بيوي_ميجرات_راوتير_راوتير_امسح` | `peewee_migrate.router.Router.clear` | دالة |
| `بيوي_ميجرات_راوتير_راوتير_كومبيل` | `peewee_migrate.router.Router.compile` | دالة |
| `بيوي_ميجرات_راوتير_فويد` | `peewee_migrate.router.void` | دالة |
| `بيوي_ميجرات_راوتير_قفل_ميجراتيونس` | `peewee_migrate.router.lock_migrations` | دالة |
| `بيوي_ميجرات_راوتير_كومبيل_ميجراتيونس` | `peewee_migrate.router.compile_migrations` | دالة |
| `بيوي_ميجرات_راوتير_مودول_راوتير` | `peewee_migrate.router.ModuleRouter` | دالة |
| `بيوي_ميجرات_راوتير_مودول_راوتير_اقرأ` | `peewee_migrate.router.ModuleRouter.read` | دالة |
| `بيوي_ميجرات_كلي_جلب_راوتير` | `peewee_migrate.cli.get_router` | دالة |
| `بيوي_ميجرات_موديلس_ميجرات_هيستوري` | `peewee_migrate.models.MigrateHistory` | دالة |
| `بيوي_ميجرات_ميجراتور_ORM` | `peewee_migrate.migrator.ORM` | دالة |
| `بيوي_ميجرات_ميجراتور_ORM_أضف` | `peewee_migrate.migrator.ORM.add` | دالة |
| `بيوي_ميجرات_ميجراتور_ORM_احذف` | `peewee_migrate.migrator.ORM.remove` | دالة |
| `بيوي_ميجرات_ميجراتور_بوستجريسقل_ميجراتور` | `peewee_migrate.migrator.PostgresqlMigrator` | دالة |
| `بيوي_ميجرات_ميجراتور_بوستجريسقل_ميجراتور_التير_تشانج_كولومن` | `peewee_migrate.migrator.PostgresqlMigrator.alter_change_column` | دالة |
| `بيوي_ميجرات_ميجراتور_تزامن_كونتيكست` | `peewee_migrate.migrator.SyncContext` | دالة |
| `بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور` | `peewee_migrate.migrator.SchemaMigrator` | دالة |
| `بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور_أضف_افتراضي` | `peewee_migrate.migrator.SchemaMigrator.add_default` | دالة |
| `بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور_أضف_فهرس` | `peewee_migrate.migrator.SchemaMigrator.add_index` | دالة |
| `بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور_التير_أضف_كولومن` | `peewee_migrate.migrator.SchemaMigrator.alter_add_column` | دالة |
| `بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور_التير_تشانج_كولومن` | `peewee_migrate.migrator.SchemaMigrator.alter_change_column` | دالة |
| `بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور_تشانج_كولومن` | `peewee_migrate.migrator.SchemaMigrator.change_column` | دالة |
| `بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور_سقل` | `peewee_migrate.migrator.SchemaMigrator.sql` | دالة |
| `بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور_فروم_داتاباس` | `peewee_migrate.migrator.SchemaMigrator.from_database` | دالة |
| `بيوي_ميجرات_ميجراتور_سقليت_ميجراتور` | `peewee_migrate.migrator.SqliteMigrator` | دالة |
| `بيوي_ميجرات_ميجراتور_سقليت_ميجراتور_أسقط_تابل` | `peewee_migrate.migrator.SqliteMigrator.drop_table` | دالة |
| `بيوي_ميجرات_ميجراتور_سقليت_ميجراتور_التير_تشانج_كولومن` | `peewee_migrate.migrator.SqliteMigrator.alter_change_column` | دالة |
| `بيوي_ميجرات_ميجراتور_مي_SQL_ميجراتور` | `peewee_migrate.migrator.MySQLMigrator` | دالة |
| `بيوي_ميجرات_ميجراتور_مي_SQL_ميجراتور_التير_تشانج_كولومن` | `peewee_migrate.migrator.MySQLMigrator.alter_change_column` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور` | `peewee_migrate.migrator.Migrator` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_أسقط_فهرس` | `peewee_migrate.migrator.Migrator.drop_index` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_أسقط_كونسترينتس` | `peewee_migrate.migrator.Migrator.drop_constraints` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_أسقط_نوت_نول` | `peewee_migrate.migrator.Migrator.drop_not_null` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_أضف_افتراضي` | `peewee_migrate.migrator.Migrator.add_default` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_أضف_فهرس` | `peewee_migrate.migrator.Migrator.add_index` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_أضف_فيلدس` | `peewee_migrate.migrator.Migrator.add_fields` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_أضف_كونسترينت` | `peewee_migrate.migrator.Migrator.add_constraint` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_أضف_نوت_نول` | `peewee_migrate.migrator.Migrator.add_not_null` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_إنشاء_موديل` | `peewee_migrate.migrator.Migrator.create_model` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_احذف_فيلدس` | `peewee_migrate.migrator.Migrator.remove_fields` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_احذف_موديل` | `peewee_migrate.migrator.Migrator.remove_model` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_تشانج_فيلدس` | `peewee_migrate.migrator.Migrator.change_fields` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_ريسيت` | `peewee_migrate.migrator.Migrator.reset` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_رينام_تابل` | `peewee_migrate.migrator.Migrator.rename_table` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_رينام_فيلد` | `peewee_migrate.migrator.Migrator.rename_field` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_سقل` | `peewee_migrate.migrator.Migrator.sql` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_شغّل` | `peewee_migrate.migrator.Migrator.run` | دالة |
| `بيوي_ميجرات_ميجراتور_ميجراتور_فاك` | `peewee_migrate.migrator.Migrator.fake` | دالة |
| `بيوي_ميجرات_وتيلس_موديل_فيلدس_جين` | `peewee_migrate.utils.model_fields_gen` | دالة |
| `بيوي_ميجرات_اوتو_TYPE_تشيكينج` | `peewee_migrate.auto.TYPE_CHECKING` | ثابت |
| `بيوي_ميجرات_اوتو_نيولين` | `peewee_migrate.auto.NEWLINE` | ثابت |
| `بيوي_ميجرات_اوتو_يندينت` | `peewee_migrate.auto.INDENT` | ثابت |
| `بيوي_ميجرات_تيمبلات_تيمبلات` | `peewee_migrate.template.TEMPLATE` | ثابت |
| `بيوي_ميجرات_راوتير_LOCK_مهلة` | `peewee_migrate.router.LOCK_TIMEOUT` | ثابت |
| `بيوي_ميجرات_راوتير_TYPE_تشيكينج` | `peewee_migrate.router.TYPE_CHECKING` | ثابت |
| `بيوي_ميجرات_راوتير_تيمبلات` | `peewee_migrate.router.TEMPLATE` | ثابت |
| `بيوي_ميجرات_راوتير_ميجرات_TABLE` | `peewee_migrate.router.MIGRATE_TABLE` | ثابت |
| `بيوي_ميجرات_راوتير_نيولين` | `peewee_migrate.router.NEWLINE` | ثابت |
| `بيوي_ميجرات_كلي_TYPE_تشيكينج` | `peewee_migrate.cli.TYPE_CHECKING` | ثابت |
| `بيوي_ميجرات_كلي_ميجرات_TABLE` | `peewee_migrate.cli.MIGRATE_TABLE` | ثابت |
| `بيوي_ميجرات_موديلس_ميجرات_TABLE` | `peewee_migrate.models.MIGRATE_TABLE` | ثابت |
| `بيوي_ميجرات_ميجراتور_TYPE_تشيكينج` | `peewee_migrate.migrator.TYPE_CHECKING` | ثابت |
| `بيوي_ميجرات_وتيلس_TYPE_تشيكينج` | `peewee_migrate.utils.TYPE_CHECKING` | ثابت |

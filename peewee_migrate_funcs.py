"""مولّد تلقائياً — مكتبة peewee_migrate لـ APL.

مكتبة peewee_migrate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية peewee_migrate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PEEWEE_MIGRATE_FUNCS = {
    "بيوي_ميجرات_اوتو_أسقط_فهرس": "peewee_migrate.auto.drop_index",
    "بيوي_ميجرات_اوتو_أسقط_فيلدس": "peewee_migrate.auto.drop_fields",
    "بيوي_ميجرات_اوتو_أضف_فهرس": "peewee_migrate.auto.add_index",
    "بيوي_ميجرات_اوتو_إنشاء_فيلدس": "peewee_migrate.auto.create_fields",
    "بيوي_ميجرات_اوتو_إنشاء_موديل": "peewee_migrate.auto.create_model",
    "بيوي_ميجرات_اوتو_احذف_موديل": "peewee_migrate.auto.remove_model",
    "بيوي_ميجرات_اوتو_اريف_إلى_بارامس": "peewee_migrate.auto.arrayf_to_params",
    "بيوي_ميجرات_اوتو_تشانج_فيلدس": "peewee_migrate.auto.change_fields",
    "بيوي_ميجرات_اوتو_تشانج_نوت_نول": "peewee_migrate.auto.change_not_null",
    "بيوي_ميجرات_اوتو_جد_فيلد_نوع": "peewee_migrate.auto.find_field_type",
    "بيوي_ميجرات_اوتو_دتف_إلى_بارامس": "peewee_migrate.auto.dtf_to_params",
    "بيوي_ميجرات_اوتو_ديف_كثير": "peewee_migrate.auto.diff_many",
    "بيوي_ميجرات_اوتو_ديف_موديل": "peewee_migrate.auto.diff_model",
    "بيوي_ميجرات_اوتو_ديف_موديل_فيلدس": "peewee_migrate.auto.diff_model_fields",
    "بيوي_ميجرات_اوتو_ديف_موديل_ينديكسيس": "peewee_migrate.auto.diff_model_indexes",
    "بيوي_ميجرات_اوتو_فك_إلى_بارامس": "peewee_migrate.auto.fk_to_params",
    "بيوي_ميجرات_اوتو_فيلد_إلى_كود": "peewee_migrate.auto.field_to_code",
    "بيوي_ميجرات_اوتو_كولومن": "peewee_migrate.auto.Column",
    "بيوي_ميجرات_اوتو_كولومن_جلب_فيلد": "peewee_migrate.auto.Column.get_field",
    "بيوي_ميجرات_اوتو_كولومن_جلب_فيلد_باراميتيرس": "peewee_migrate.auto.Column.get_field_parameters",
    "بيوي_ميجرات_اوتو_كومبار_فيلدس": "peewee_migrate.auto.compare_fields",
    "بيوي_ميجرات_اوتو_كونسترينتس_إلى_كود": "peewee_migrate.auto.constraints_to_code",
    "بيوي_ميجرات_اوتو_موديل_إلى_كود": "peewee_migrate.auto.model_to_code",
    "بيوي_ميجرات_راوتير_أساس_راوتير": "peewee_migrate.router.BaseRouter",
    "بيوي_ميجرات_راوتير_أساس_راوتير_إنشاء": "peewee_migrate.router.BaseRouter.create",
    "بيوي_ميجرات_راوتير_أساس_راوتير_اقرأ": "peewee_migrate.router.BaseRouter.read",
    "بيوي_ميجرات_راوتير_أساس_راوتير_امسح": "peewee_migrate.router.BaseRouter.clear",
    "بيوي_ميجرات_راوتير_أساس_راوتير_رولباك": "peewee_migrate.router.BaseRouter.rollback",
    "بيوي_ميجرات_راوتير_أساس_راوتير_شغّل": "peewee_migrate.router.BaseRouter.run",
    "بيوي_ميجرات_راوتير_أساس_راوتير_شغّل_واحد": "peewee_migrate.router.BaseRouter.run_one",
    "بيوي_ميجرات_راوتير_أساس_راوتير_كومبيل": "peewee_migrate.router.BaseRouter.compile",
    "بيوي_ميجرات_راوتير_أساس_راوتير_موديل": "peewee_migrate.router.BaseRouter.model",
    "بيوي_ميجرات_راوتير_أساس_راوتير_ميجراتور": "peewee_migrate.router.BaseRouter.migrator",
    "بيوي_ميجرات_راوتير_أساس_راوتير_ميرج": "peewee_migrate.router.BaseRouter.merge",
    "بيوي_ميجرات_راوتير_حمّل_موديلس": "peewee_migrate.router.load_models",
    "بيوي_ميجرات_راوتير_راوتير": "peewee_migrate.router.Router",
    "بيوي_ميجرات_راوتير_راوتير_اقرأ": "peewee_migrate.router.Router.read",
    "بيوي_ميجرات_راوتير_راوتير_امسح": "peewee_migrate.router.Router.clear",
    "بيوي_ميجرات_راوتير_راوتير_كومبيل": "peewee_migrate.router.Router.compile",
    "بيوي_ميجرات_راوتير_فويد": "peewee_migrate.router.void",
    "بيوي_ميجرات_راوتير_قفل_ميجراتيونس": "peewee_migrate.router.lock_migrations",
    "بيوي_ميجرات_راوتير_كومبيل_ميجراتيونس": "peewee_migrate.router.compile_migrations",
    "بيوي_ميجرات_راوتير_مودول_راوتير": "peewee_migrate.router.ModuleRouter",
    "بيوي_ميجرات_راوتير_مودول_راوتير_اقرأ": "peewee_migrate.router.ModuleRouter.read",
    "بيوي_ميجرات_كلي_جلب_راوتير": "peewee_migrate.cli.get_router",
    "بيوي_ميجرات_موديلس_ميجرات_هيستوري": "peewee_migrate.models.MigrateHistory",
    "بيوي_ميجرات_ميجراتور_ORM": "peewee_migrate.migrator.ORM",
    "بيوي_ميجرات_ميجراتور_ORM_أضف": "peewee_migrate.migrator.ORM.add",
    "بيوي_ميجرات_ميجراتور_ORM_احذف": "peewee_migrate.migrator.ORM.remove",
    "بيوي_ميجرات_ميجراتور_بوستجريسقل_ميجراتور": "peewee_migrate.migrator.PostgresqlMigrator",
    "بيوي_ميجرات_ميجراتور_بوستجريسقل_ميجراتور_التير_تشانج_كولومن": "peewee_migrate.migrator.PostgresqlMigrator.alter_change_column",
    "بيوي_ميجرات_ميجراتور_تزامن_كونتيكست": "peewee_migrate.migrator.SyncContext",
    "بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور": "peewee_migrate.migrator.SchemaMigrator",
    "بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور_أضف_افتراضي": "peewee_migrate.migrator.SchemaMigrator.add_default",
    "بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور_أضف_فهرس": "peewee_migrate.migrator.SchemaMigrator.add_index",
    "بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور_التير_أضف_كولومن": "peewee_migrate.migrator.SchemaMigrator.alter_add_column",
    "بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور_التير_تشانج_كولومن": "peewee_migrate.migrator.SchemaMigrator.alter_change_column",
    "بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور_تشانج_كولومن": "peewee_migrate.migrator.SchemaMigrator.change_column",
    "بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور_سقل": "peewee_migrate.migrator.SchemaMigrator.sql",
    "بيوي_ميجرات_ميجراتور_ستشيما_ميجراتور_فروم_داتاباس": "peewee_migrate.migrator.SchemaMigrator.from_database",
    "بيوي_ميجرات_ميجراتور_سقليت_ميجراتور": "peewee_migrate.migrator.SqliteMigrator",
    "بيوي_ميجرات_ميجراتور_سقليت_ميجراتور_أسقط_تابل": "peewee_migrate.migrator.SqliteMigrator.drop_table",
    "بيوي_ميجرات_ميجراتور_سقليت_ميجراتور_التير_تشانج_كولومن": "peewee_migrate.migrator.SqliteMigrator.alter_change_column",
    "بيوي_ميجرات_ميجراتور_مي_SQL_ميجراتور": "peewee_migrate.migrator.MySQLMigrator",
    "بيوي_ميجرات_ميجراتور_مي_SQL_ميجراتور_التير_تشانج_كولومن": "peewee_migrate.migrator.MySQLMigrator.alter_change_column",
    "بيوي_ميجرات_ميجراتور_ميجراتور": "peewee_migrate.migrator.Migrator",
    "بيوي_ميجرات_ميجراتور_ميجراتور_أسقط_فهرس": "peewee_migrate.migrator.Migrator.drop_index",
    "بيوي_ميجرات_ميجراتور_ميجراتور_أسقط_كونسترينتس": "peewee_migrate.migrator.Migrator.drop_constraints",
    "بيوي_ميجرات_ميجراتور_ميجراتور_أسقط_نوت_نول": "peewee_migrate.migrator.Migrator.drop_not_null",
    "بيوي_ميجرات_ميجراتور_ميجراتور_أضف_افتراضي": "peewee_migrate.migrator.Migrator.add_default",
    "بيوي_ميجرات_ميجراتور_ميجراتور_أضف_فهرس": "peewee_migrate.migrator.Migrator.add_index",
    "بيوي_ميجرات_ميجراتور_ميجراتور_أضف_فيلدس": "peewee_migrate.migrator.Migrator.add_fields",
    "بيوي_ميجرات_ميجراتور_ميجراتور_أضف_كونسترينت": "peewee_migrate.migrator.Migrator.add_constraint",
    "بيوي_ميجرات_ميجراتور_ميجراتور_أضف_نوت_نول": "peewee_migrate.migrator.Migrator.add_not_null",
    "بيوي_ميجرات_ميجراتور_ميجراتور_إنشاء_موديل": "peewee_migrate.migrator.Migrator.create_model",
    "بيوي_ميجرات_ميجراتور_ميجراتور_احذف_فيلدس": "peewee_migrate.migrator.Migrator.remove_fields",
    "بيوي_ميجرات_ميجراتور_ميجراتور_احذف_موديل": "peewee_migrate.migrator.Migrator.remove_model",
    "بيوي_ميجرات_ميجراتور_ميجراتور_تشانج_فيلدس": "peewee_migrate.migrator.Migrator.change_fields",
    "بيوي_ميجرات_ميجراتور_ميجراتور_ريسيت": "peewee_migrate.migrator.Migrator.reset",
    "بيوي_ميجرات_ميجراتور_ميجراتور_رينام_تابل": "peewee_migrate.migrator.Migrator.rename_table",
    "بيوي_ميجرات_ميجراتور_ميجراتور_رينام_فيلد": "peewee_migrate.migrator.Migrator.rename_field",
    "بيوي_ميجرات_ميجراتور_ميجراتور_سقل": "peewee_migrate.migrator.Migrator.sql",
    "بيوي_ميجرات_ميجراتور_ميجراتور_شغّل": "peewee_migrate.migrator.Migrator.run",
    "بيوي_ميجرات_ميجراتور_ميجراتور_فاك": "peewee_migrate.migrator.Migrator.fake",
    "بيوي_ميجرات_وتيلس_موديل_فيلدس_جين": "peewee_migrate.utils.model_fields_gen",
}

PEEWEE_MIGRATE_CONSTS = {
    "بيوي_ميجرات_اوتو_TYPE_تشيكينج": "peewee_migrate.auto.TYPE_CHECKING",
    "بيوي_ميجرات_اوتو_نيولين": "peewee_migrate.auto.NEWLINE",
    "بيوي_ميجرات_اوتو_يندينت": "peewee_migrate.auto.INDENT",
    "بيوي_ميجرات_تيمبلات_تيمبلات": "peewee_migrate.template.TEMPLATE",
    "بيوي_ميجرات_راوتير_LOCK_مهلة": "peewee_migrate.router.LOCK_TIMEOUT",
    "بيوي_ميجرات_راوتير_TYPE_تشيكينج": "peewee_migrate.router.TYPE_CHECKING",
    "بيوي_ميجرات_راوتير_تيمبلات": "peewee_migrate.router.TEMPLATE",
    "بيوي_ميجرات_راوتير_ميجرات_TABLE": "peewee_migrate.router.MIGRATE_TABLE",
    "بيوي_ميجرات_راوتير_نيولين": "peewee_migrate.router.NEWLINE",
    "بيوي_ميجرات_كلي_TYPE_تشيكينج": "peewee_migrate.cli.TYPE_CHECKING",
    "بيوي_ميجرات_كلي_ميجرات_TABLE": "peewee_migrate.cli.MIGRATE_TABLE",
    "بيوي_ميجرات_موديلس_ميجرات_TABLE": "peewee_migrate.models.MIGRATE_TABLE",
    "بيوي_ميجرات_ميجراتور_TYPE_تشيكينج": "peewee_migrate.migrator.TYPE_CHECKING",
    "بيوي_ميجرات_وتيلس_TYPE_تشيكينج": "peewee_migrate.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['peewee_migrate', 'peewee_migrate.auto', 'peewee_migrate.cli', 'peewee_migrate.migrator', 'peewee_migrate.models', 'peewee_migrate.router', 'peewee_migrate.template', 'peewee_migrate.utils']
IMPORT_CHECK = r"(?<![\w.])(?:peewee_migrate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PEEWEE_MIGRATE_HELP = [
    "# peewee_migrate - مكتبة peewee_migrate للغة APL",
]

_PEEWEE_MIGRATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _peewee_migrate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PEEWEE_MIGRATE_CONSTS:
        return PEEWEE_MIGRATE_CONSTS[word]
    if word in PEEWEE_MIGRATE_FUNCS:
        return PEEWEE_MIGRATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PEEWEE_MIGRATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PEEWEE_MIGRATE_TOKEN.sub(_peewee_migrate_replace, text)

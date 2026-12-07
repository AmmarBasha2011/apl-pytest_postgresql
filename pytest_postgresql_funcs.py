"""مولّد تلقائياً — مكتبة pytest_postgresql لـ APL.

مكتبة pytest_postgresql للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_postgresql، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_POSTGRESQL_FUNCS = {
    "بيتيست_بوستجريسقل_إعادة_محاولة_إعادة_محاولة": "pytest_postgresql.retry.retry",
    "بيتيست_بوستجريسقل_إعادة_محاولة_إعادة_محاولة_اسينك": "pytest_postgresql.retry.retry_async",
    "بيتيست_بوستجريسقل_إعادة_محاولة_جلب_كورينت_تاريخ_ووقت": "pytest_postgresql.retry.get_current_datetime",
    "بيتيست_بوستجريسقل_إعداد_بوستجر_SQL_إعداد": "pytest_postgresql.config.PostgreSQLConfig",
    "بيتيست_بوستجريسقل_إعداد_جلب_إعداد": "pytest_postgresql.config.get_config",
    "بيتيست_بوستجريسقل_إعداد_ديتيكت_باثس": "pytest_postgresql.config.detect_paths",
    "بيتيست_بوستجريسقل_إعداد_فاليدات_إنشاء_ستراتيجي": "pytest_postgresql.config.validate_create_strategy",
    "بيتيست_بوستجريسقل_بلوجين_بيتيست_ادوبتيون": "pytest_postgresql.plugin.pytest_addoption",
    "بيتيست_بوستجريسقل_بلوجين_بيتيست_كونفيجور": "pytest_postgresql.plugin.pytest_configure",
    "بيتيست_بوستجريسقل_جانيتور_أساس_داتاباس_جانيتور": "pytest_postgresql.janitor.BaseDatabaseJanitor",
    "بيتيست_بوستجريسقل_جانيتور_أساس_داتاباس_جانيتور_هل_تيمبلات": "pytest_postgresql.janitor.BaseDatabaseJanitor.is_template",
    "بيتيست_بوستجريسقل_جانيتور_اسينك_داتاباس_جانيتور": "pytest_postgresql.janitor.AsyncDatabaseJanitor",
    "بيتيست_بوستجريسقل_جانيتور_اسينك_داتاباس_جانيتور_أسقط": "pytest_postgresql.janitor.AsyncDatabaseJanitor.drop",
    "بيتيست_بوستجريسقل_جانيتور_اسينك_داتاباس_جانيتور_حمّل": "pytest_postgresql.janitor.AsyncDatabaseJanitor.load",
    "بيتيست_بوستجريسقل_جانيتور_اسينك_داتاباس_جانيتور_كورسور": "pytest_postgresql.janitor.AsyncDatabaseJanitor.cursor",
    "بيتيست_بوستجريسقل_جانيتور_اسينك_داتاباس_جانيتور_ينيت": "pytest_postgresql.janitor.AsyncDatabaseJanitor.init",
    "بيتيست_بوستجريسقل_جانيتور_داتاباس_جانيتور": "pytest_postgresql.janitor.DatabaseJanitor",
    "بيتيست_بوستجريسقل_جانيتور_داتاباس_جانيتور_أسقط": "pytest_postgresql.janitor.DatabaseJanitor.drop",
    "بيتيست_بوستجريسقل_جانيتور_داتاباس_جانيتور_حمّل": "pytest_postgresql.janitor.DatabaseJanitor.load",
    "بيتيست_بوستجريسقل_جانيتور_داتاباس_جانيتور_كورسور": "pytest_postgresql.janitor.DatabaseJanitor.cursor",
    "بيتيست_بوستجريسقل_جانيتور_داتاباس_جانيتور_ينيت": "pytest_postgresql.janitor.DatabaseJanitor.init",
    "بيتيست_بوستجريسقل_فاكتوريس_بروسيس_بوستجريسقل_بروك": "pytest_postgresql.factories.process.postgresql_proc",
    "بيتيست_بوستجريسقل_فاكتوريس_كلينت_بوستجريسقل": "pytest_postgresql.factories.client.postgresql",
    "بيتيست_بوستجريسقل_فاكتوريس_كلينت_بوستجريسقل_اسينك": "pytest_postgresql.factories.client.postgresql_async",
    "بيتيست_بوستجريسقل_فاكتوريس_نوبروسيس_بوستجريسقل_نوبروك": "pytest_postgresql.factories.noprocess.postgresql_noproc",
    "بيتيست_بوستجريسقل_فاكتوريس_نوبروسيس_كسديستيفي_دبنام": "pytest_postgresql.factories.noprocess.xdistify_dbname",
    "بيتيست_بوستجريسقل_لودير_بويلد_لودير": "pytest_postgresql.loader.build_loader",
    "بيتيست_بوستجريسقل_لودير_سقل": "pytest_postgresql.loader.sql",
    "بيتيست_بوستجريسقل_لودير_سقل_اسينك": "pytest_postgresql.loader.sql_async",
    "بيتيست_بوستجريسقل_يكسيبتيونس_بوستجر_SQL_ونسوبورتيد": "pytest_postgresql.exceptions.PostgreSQLUnsupported",
    "بيتيست_بوستجريسقل_يكسيبتيونس_بوستجر_SQL_ونسوبورتيد_ونسوبورتيد_فيرسيون": "pytest_postgresql.exceptions.PostgreSQLUnsupported.unsupported_version",
    "بيتيست_بوستجريسقل_يكسيبتيونس_يكسيكوتابل_ميسينج_استثناء": "pytest_postgresql.exceptions.ExecutableMissingException",
    "بيتيست_بوستجريسقل_يكسيبتيونس_يكسيكوتابل_ميسينج_استثناء_بج_إعداد_ونوسابل": "pytest_postgresql.exceptions.ExecutableMissingException.pg_config_unusable",
    "بيتيست_بوستجريسقل_يكسيبتيونس_يكسيكوتابل_ميسينج_استثناء_ديسكوفيري_فيليد": "pytest_postgresql.exceptions.ExecutableMissingException.discovery_failed",
    "بيتيست_بوستجريسقل_يكسيبتيونس_يكسيكوتابل_ميسينج_استثناء_فيرسيون_ونريدابل": "pytest_postgresql.exceptions.ExecutableMissingException.version_unreadable",
    "بيتيست_بوستجريسقل_يكسيبتيونس_يكسيكوتابل_ميسينج_استثناء_نوت_ين_بيندير": "pytest_postgresql.exceptions.ExecutableMissingException.not_in_bindir",
    "بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور": "pytest_postgresql.executors.proc.PostgreSQLExecutor",
    "بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_إيقاف": "pytest_postgresql.executors.proc.PostgreSQLExecutor.stop",
    "بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_انتظار_فور_بوستجريس": "pytest_postgresql.executors.proc.PostgreSQLExecutor.wait_for_postgres",
    "بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_بدء": "pytest_postgresql.executors.proc.PostgreSQLExecutor.start",
    "بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_تشيك_سوبروسيس": "pytest_postgresql.executors.proc.PostgreSQLExecutor.check_subprocess",
    "بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_رونينج": "pytest_postgresql.executors.proc.PostgreSQLExecutor.running",
    "بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_كلين_ديريكتوري": "pytest_postgresql.executors.proc.PostgreSQLExecutor.clean_directory",
    "بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_ينيت_ديريكتوري": "pytest_postgresql.executors.proc.PostgreSQLExecutor.init_directory",
    "بيتيست_بوستجريسقل_يكسيكوتورس_نوب_نوب_يكسيكوتور": "pytest_postgresql.executors.noop.NoopExecutor",
}

PYTEST_POSTGRESQL_CONSTS = {
    "بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_UNIX_PROC_START_كوماند": "pytest_postgresql.executors.proc.PostgreSQLExecutor.UNIX_PROC_START_COMMAND",
    "بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_نوافذ_PROC_START_كوماند": "pytest_postgresql.executors.proc.PostgreSQLExecutor.WINDOWS_PROC_START_COMMAND",
}

IMPORT_MODULES = ['pytest_postgresql', 'pytest_postgresql.config', 'pytest_postgresql.exceptions', 'pytest_postgresql.executors.noop', 'pytest_postgresql.executors.proc', 'pytest_postgresql.factories.client', 'pytest_postgresql.factories.noprocess', 'pytest_postgresql.factories.process', 'pytest_postgresql.janitor', 'pytest_postgresql.loader', 'pytest_postgresql.plugin', 'pytest_postgresql.retry']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_postgresql)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_POSTGRESQL_HELP = [
    "# pytest_postgresql - مكتبة pytest_postgresql للغة APL",
]

_PYTEST_POSTGRESQL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_postgresql_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_POSTGRESQL_CONSTS:
        return PYTEST_POSTGRESQL_CONSTS[word]
    if word in PYTEST_POSTGRESQL_FUNCS:
        return PYTEST_POSTGRESQL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_POSTGRESQL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_POSTGRESQL_TOKEN.sub(_pytest_postgresql_replace, text)

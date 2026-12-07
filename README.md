# مكتبة pytest_postgresql للغة APL

مكتبة pytest_postgresql للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_postgresql`.

## التثبيت

```
عمار مكتبة تحميل pytest_postgresql
```

أو من داخل مشروعك:

```apl
استورد pytest_postgresql
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_postgresql`، فلازم تكون متسطبة:

```
pip install pytest-postgresql
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 45، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_بوستجريسقل_إعادة_محاولة_إعادة_محاولة` | `pytest_postgresql.retry.retry` | دالة |
| `بيتيست_بوستجريسقل_إعادة_محاولة_إعادة_محاولة_اسينك` | `pytest_postgresql.retry.retry_async` | دالة |
| `بيتيست_بوستجريسقل_إعادة_محاولة_جلب_كورينت_تاريخ_ووقت` | `pytest_postgresql.retry.get_current_datetime` | دالة |
| `بيتيست_بوستجريسقل_إعداد_بوستجر_SQL_إعداد` | `pytest_postgresql.config.PostgreSQLConfig` | دالة |
| `بيتيست_بوستجريسقل_إعداد_جلب_إعداد` | `pytest_postgresql.config.get_config` | دالة |
| `بيتيست_بوستجريسقل_إعداد_ديتيكت_باثس` | `pytest_postgresql.config.detect_paths` | دالة |
| `بيتيست_بوستجريسقل_إعداد_فاليدات_إنشاء_ستراتيجي` | `pytest_postgresql.config.validate_create_strategy` | دالة |
| `بيتيست_بوستجريسقل_بلوجين_بيتيست_ادوبتيون` | `pytest_postgresql.plugin.pytest_addoption` | دالة |
| `بيتيست_بوستجريسقل_بلوجين_بيتيست_كونفيجور` | `pytest_postgresql.plugin.pytest_configure` | دالة |
| `بيتيست_بوستجريسقل_جانيتور_أساس_داتاباس_جانيتور` | `pytest_postgresql.janitor.BaseDatabaseJanitor` | دالة |
| `بيتيست_بوستجريسقل_جانيتور_أساس_داتاباس_جانيتور_هل_تيمبلات` | `pytest_postgresql.janitor.BaseDatabaseJanitor.is_template` | دالة |
| `بيتيست_بوستجريسقل_جانيتور_اسينك_داتاباس_جانيتور` | `pytest_postgresql.janitor.AsyncDatabaseJanitor` | دالة |
| `بيتيست_بوستجريسقل_جانيتور_اسينك_داتاباس_جانيتور_أسقط` | `pytest_postgresql.janitor.AsyncDatabaseJanitor.drop` | دالة |
| `بيتيست_بوستجريسقل_جانيتور_اسينك_داتاباس_جانيتور_حمّل` | `pytest_postgresql.janitor.AsyncDatabaseJanitor.load` | دالة |
| `بيتيست_بوستجريسقل_جانيتور_اسينك_داتاباس_جانيتور_كورسور` | `pytest_postgresql.janitor.AsyncDatabaseJanitor.cursor` | دالة |
| `بيتيست_بوستجريسقل_جانيتور_اسينك_داتاباس_جانيتور_ينيت` | `pytest_postgresql.janitor.AsyncDatabaseJanitor.init` | دالة |
| `بيتيست_بوستجريسقل_جانيتور_داتاباس_جانيتور` | `pytest_postgresql.janitor.DatabaseJanitor` | دالة |
| `بيتيست_بوستجريسقل_جانيتور_داتاباس_جانيتور_أسقط` | `pytest_postgresql.janitor.DatabaseJanitor.drop` | دالة |
| `بيتيست_بوستجريسقل_جانيتور_داتاباس_جانيتور_حمّل` | `pytest_postgresql.janitor.DatabaseJanitor.load` | دالة |
| `بيتيست_بوستجريسقل_جانيتور_داتاباس_جانيتور_كورسور` | `pytest_postgresql.janitor.DatabaseJanitor.cursor` | دالة |
| `بيتيست_بوستجريسقل_جانيتور_داتاباس_جانيتور_ينيت` | `pytest_postgresql.janitor.DatabaseJanitor.init` | دالة |
| `بيتيست_بوستجريسقل_فاكتوريس_بروسيس_بوستجريسقل_بروك` | `pytest_postgresql.factories.process.postgresql_proc` | دالة |
| `بيتيست_بوستجريسقل_فاكتوريس_كلينت_بوستجريسقل` | `pytest_postgresql.factories.client.postgresql` | دالة |
| `بيتيست_بوستجريسقل_فاكتوريس_كلينت_بوستجريسقل_اسينك` | `pytest_postgresql.factories.client.postgresql_async` | دالة |
| `بيتيست_بوستجريسقل_فاكتوريس_نوبروسيس_بوستجريسقل_نوبروك` | `pytest_postgresql.factories.noprocess.postgresql_noproc` | دالة |
| `بيتيست_بوستجريسقل_فاكتوريس_نوبروسيس_كسديستيفي_دبنام` | `pytest_postgresql.factories.noprocess.xdistify_dbname` | دالة |
| `بيتيست_بوستجريسقل_لودير_بويلد_لودير` | `pytest_postgresql.loader.build_loader` | دالة |
| `بيتيست_بوستجريسقل_لودير_سقل` | `pytest_postgresql.loader.sql` | دالة |
| `بيتيست_بوستجريسقل_لودير_سقل_اسينك` | `pytest_postgresql.loader.sql_async` | دالة |
| `بيتيست_بوستجريسقل_يكسيبتيونس_بوستجر_SQL_ونسوبورتيد` | `pytest_postgresql.exceptions.PostgreSQLUnsupported` | دالة |
| `بيتيست_بوستجريسقل_يكسيبتيونس_بوستجر_SQL_ونسوبورتيد_ونسوبورتيد_فيرسيون` | `pytest_postgresql.exceptions.PostgreSQLUnsupported.unsupported_version` | دالة |
| `بيتيست_بوستجريسقل_يكسيبتيونس_يكسيكوتابل_ميسينج_استثناء` | `pytest_postgresql.exceptions.ExecutableMissingException` | دالة |
| `بيتيست_بوستجريسقل_يكسيبتيونس_يكسيكوتابل_ميسينج_استثناء_بج_إعداد_ونوسابل` | `pytest_postgresql.exceptions.ExecutableMissingException.pg_config_unusable` | دالة |
| `بيتيست_بوستجريسقل_يكسيبتيونس_يكسيكوتابل_ميسينج_استثناء_ديسكوفيري_فيليد` | `pytest_postgresql.exceptions.ExecutableMissingException.discovery_failed` | دالة |
| `بيتيست_بوستجريسقل_يكسيبتيونس_يكسيكوتابل_ميسينج_استثناء_فيرسيون_ونريدابل` | `pytest_postgresql.exceptions.ExecutableMissingException.version_unreadable` | دالة |
| `بيتيست_بوستجريسقل_يكسيبتيونس_يكسيكوتابل_ميسينج_استثناء_نوت_ين_بيندير` | `pytest_postgresql.exceptions.ExecutableMissingException.not_in_bindir` | دالة |
| `بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور` | `pytest_postgresql.executors.proc.PostgreSQLExecutor` | دالة |
| `بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_إيقاف` | `pytest_postgresql.executors.proc.PostgreSQLExecutor.stop` | دالة |
| `بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_انتظار_فور_بوستجريس` | `pytest_postgresql.executors.proc.PostgreSQLExecutor.wait_for_postgres` | دالة |
| `بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_بدء` | `pytest_postgresql.executors.proc.PostgreSQLExecutor.start` | دالة |
| `بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_تشيك_سوبروسيس` | `pytest_postgresql.executors.proc.PostgreSQLExecutor.check_subprocess` | دالة |
| `بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_رونينج` | `pytest_postgresql.executors.proc.PostgreSQLExecutor.running` | دالة |
| `بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_كلين_ديريكتوري` | `pytest_postgresql.executors.proc.PostgreSQLExecutor.clean_directory` | دالة |
| `بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_ينيت_ديريكتوري` | `pytest_postgresql.executors.proc.PostgreSQLExecutor.init_directory` | دالة |
| `بيتيست_بوستجريسقل_يكسيكوتورس_نوب_نوب_يكسيكوتور` | `pytest_postgresql.executors.noop.NoopExecutor` | دالة |
| `بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_UNIX_PROC_START_كوماند` | `pytest_postgresql.executors.proc.PostgreSQLExecutor.UNIX_PROC_START_COMMAND` | ثابت |
| `بيتيست_بوستجريسقل_يكسيكوتورس_بروك_بوستجر_SQL_يكسيكوتور_نوافذ_PROC_START_كوماند` | `pytest_postgresql.executors.proc.PostgreSQLExecutor.WINDOWS_PROC_START_COMMAND` | ثابت |

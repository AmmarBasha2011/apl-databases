"""مولّد تلقائياً — مكتبة databases لـ APL.

مكتبة databases للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية databases، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATABASES_FUNCS = {
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_باكيند": "databases.backends.asyncmy.AsyncMyBackend",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_باكيند_ديسكونيكت": "databases.backends.asyncmy.AsyncMyBackend.disconnect",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_باكيند_كونيكت": "databases.backends.asyncmy.AsyncMyBackend.connect",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_باكيند_كونيكتيون": "databases.backends.asyncmy.AsyncMyBackend.connection",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_ترانساكتيون": "databases.backends.asyncmy.AsyncMyTransaction",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_ترانساكتيون_بدء": "databases.backends.asyncmy.AsyncMyTransaction.start",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_ترانساكتيون_رولباك": "databases.backends.asyncmy.AsyncMyTransaction.rollback",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_ترانساكتيون_كوميت": "databases.backends.asyncmy.AsyncMyTransaction.commit",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_كونيكتيون": "databases.backends.asyncmy.AsyncMyConnection",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_كونيكتيون_اكوير": "databases.backends.asyncmy.AsyncMyConnection.acquire",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_كونيكتيون_ترانساكتيون": "databases.backends.asyncmy.AsyncMyConnection.transaction",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_كونيكتيون_ريليس": "databases.backends.asyncmy.AsyncMyConnection.release",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_كونيكتيون_فيتش_كل": "databases.backends.asyncmy.AsyncMyConnection.fetch_all",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_كونيكتيون_فيتش_واحد": "databases.backends.asyncmy.AsyncMyConnection.fetch_one",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_كونيكتيون_كرر": "databases.backends.asyncmy.AsyncMyConnection.iterate",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_كونيكتيون_يكسيكوت": "databases.backends.asyncmy.AsyncMyConnection.execute",
    "داتاباسيس_باكيندس_اسينكمي_اسينك_مي_كونيكتيون_يكسيكوت_كثير": "databases.backends.asyncmy.AsyncMyConnection.execute_many",
    "داتاباسيس_باكيندس_اسينكمي_كومبيلاتيون_كونتيكست": "databases.backends.asyncmy.CompilationContext",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_باكيند": "databases.backends.postgres.PostgresBackend",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_باكيند_ديسكونيكت": "databases.backends.postgres.PostgresBackend.disconnect",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_باكيند_كونيكت": "databases.backends.postgres.PostgresBackend.connect",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_باكيند_كونيكتيون": "databases.backends.postgres.PostgresBackend.connection",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_ترانساكتيون": "databases.backends.postgres.PostgresTransaction",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_ترانساكتيون_بدء": "databases.backends.postgres.PostgresTransaction.start",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_ترانساكتيون_رولباك": "databases.backends.postgres.PostgresTransaction.rollback",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_ترانساكتيون_كوميت": "databases.backends.postgres.PostgresTransaction.commit",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_كونيكتيون": "databases.backends.postgres.PostgresConnection",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_كونيكتيون_اكوير": "databases.backends.postgres.PostgresConnection.acquire",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_كونيكتيون_ترانساكتيون": "databases.backends.postgres.PostgresConnection.transaction",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_كونيكتيون_ريليس": "databases.backends.postgres.PostgresConnection.release",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_كونيكتيون_فيتش_فال": "databases.backends.postgres.PostgresConnection.fetch_val",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_كونيكتيون_فيتش_كل": "databases.backends.postgres.PostgresConnection.fetch_all",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_كونيكتيون_فيتش_واحد": "databases.backends.postgres.PostgresConnection.fetch_one",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_كونيكتيون_كرر": "databases.backends.postgres.PostgresConnection.iterate",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_كونيكتيون_يكسيكوت": "databases.backends.postgres.PostgresConnection.execute",
    "داتاباسيس_باكيندس_بوستجريس_بوستجريس_كونيكتيون_يكسيكوت_كثير": "databases.backends.postgres.PostgresConnection.execute_many",
    "داتاباسيس_باكيندس_دياليكتس_بسيكوبج_PG_دياليكت_بسيكوبج": "databases.backends.dialects.psycopg.PGDialect_psycopg",
    "داتاباسيس_باكيندس_دياليكتس_بسيكوبج_PG_نوميريك": "databases.backends.dialects.psycopg.PGNumeric",
    "داتاباسيس_باكيندس_دياليكتس_بسيكوبج_PG_نوميريك_بيند_بروسيسور": "databases.backends.dialects.psycopg.PGNumeric.bind_processor",
    "داتاباسيس_باكيندس_دياليكتس_بسيكوبج_PG_نوميريك_نتيجة_بروسيسور": "databases.backends.dialects.psycopg.PGNumeric.result_processor",
    "داتاباسيس_باكيندس_دياليكتس_بسيكوبج_PG_يكسيكوتيون_كونتيكست_بسيكوبج": "databases.backends.dialects.psycopg.PGExecutionContext_psycopg",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_باكيند": "databases.backends.sqlite.SQLiteBackend",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_باكيند_ديسكونيكت": "databases.backends.sqlite.SQLiteBackend.disconnect",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_باكيند_كونيكت": "databases.backends.sqlite.SQLiteBackend.connect",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_باكيند_كونيكتيون": "databases.backends.sqlite.SQLiteBackend.connection",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_بول": "databases.backends.sqlite.SQLitePool",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_بول_اكوير": "databases.backends.sqlite.SQLitePool.acquire",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_بول_ريليس": "databases.backends.sqlite.SQLitePool.release",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_ترانساكتيون": "databases.backends.sqlite.SQLiteTransaction",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_ترانساكتيون_بدء": "databases.backends.sqlite.SQLiteTransaction.start",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_ترانساكتيون_رولباك": "databases.backends.sqlite.SQLiteTransaction.rollback",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_ترانساكتيون_كوميت": "databases.backends.sqlite.SQLiteTransaction.commit",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_كونيكتيون": "databases.backends.sqlite.SQLiteConnection",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_كونيكتيون_اكوير": "databases.backends.sqlite.SQLiteConnection.acquire",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_كونيكتيون_ترانساكتيون": "databases.backends.sqlite.SQLiteConnection.transaction",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_كونيكتيون_ريليس": "databases.backends.sqlite.SQLiteConnection.release",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_كونيكتيون_فيتش_كل": "databases.backends.sqlite.SQLiteConnection.fetch_all",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_كونيكتيون_فيتش_واحد": "databases.backends.sqlite.SQLiteConnection.fetch_one",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_كونيكتيون_كرر": "databases.backends.sqlite.SQLiteConnection.iterate",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_كونيكتيون_يكسيكوت": "databases.backends.sqlite.SQLiteConnection.execute",
    "داتاباسيس_باكيندس_سقليت_SQ_ليت_كونيكتيون_يكسيكوت_كثير": "databases.backends.sqlite.SQLiteConnection.execute_many",
    "داتاباسيس_باكيندس_سقليت_كومبيلاتيون_كونتيكست": "databases.backends.sqlite.CompilationContext",
    "داتاباسيس_باكيندس_كومبيليرس_بسيكوبج_APG_كومبيلير_بسيكوبج_2": "databases.backends.compilers.psycopg.APGCompiler_psycopg2",
    "داتاباسيس_باكيندس_كومبيليرس_بسيكوبج_APG_كومبيلير_بسيكوبج_2_كونستروكت_بارامس": "databases.backends.compilers.psycopg.APGCompiler_psycopg2.construct_params",
    "داتاباسيس_باكيندس_كومون_ريكوردس_إنشاء_كولومن_مابس": "databases.backends.common.records.create_column_maps",
    "داتاباسيس_باكيندس_كومون_ريكوردس_رو": "databases.backends.common.records.Row",
    "داتاباسيس_باكيندس_كومون_ريكوردس_رو_قيم": "databases.backends.common.records.Row.values",
    "داتاباسيس_باكيندس_كومون_ريكوردس_رو_مفاتيح": "databases.backends.common.records.Row.keys",
    "داتاباسيس_باكيندس_كومون_ريكوردس_ريكورد": "databases.backends.common.records.Record",
    "داتاباسيس_باكيندس_كومون_ريكوردس_ريكورد_قيم": "databases.backends.common.records.Record.values",
    "داتاباسيس_باكيندس_كومون_ريكوردس_ريكورد_مفاتيح": "databases.backends.common.records.Record.keys",
    "داتاباسيس_باكيندس_يوبج_كومبيلاتيون_كونتيكست": "databases.backends.aiopg.CompilationContext",
    "داتاباسيس_باكيندس_يوبج_يوبج_باكيند": "databases.backends.aiopg.AiopgBackend",
    "داتاباسيس_باكيندس_يوبج_يوبج_باكيند_ديسكونيكت": "databases.backends.aiopg.AiopgBackend.disconnect",
    "داتاباسيس_باكيندس_يوبج_يوبج_باكيند_كونيكت": "databases.backends.aiopg.AiopgBackend.connect",
    "داتاباسيس_باكيندس_يوبج_يوبج_باكيند_كونيكتيون": "databases.backends.aiopg.AiopgBackend.connection",
    "داتاباسيس_باكيندس_يوبج_يوبج_ترانساكتيون": "databases.backends.aiopg.AiopgTransaction",
    "داتاباسيس_باكيندس_يوبج_يوبج_ترانساكتيون_بدء": "databases.backends.aiopg.AiopgTransaction.start",
    "داتاباسيس_باكيندس_يوبج_يوبج_ترانساكتيون_رولباك": "databases.backends.aiopg.AiopgTransaction.rollback",
    "داتاباسيس_باكيندس_يوبج_يوبج_ترانساكتيون_كوميت": "databases.backends.aiopg.AiopgTransaction.commit",
    "داتاباسيس_باكيندس_يوبج_يوبج_كونيكتيون": "databases.backends.aiopg.AiopgConnection",
    "داتاباسيس_باكيندس_يوبج_يوبج_كونيكتيون_اكوير": "databases.backends.aiopg.AiopgConnection.acquire",
    "داتاباسيس_باكيندس_يوبج_يوبج_كونيكتيون_ترانساكتيون": "databases.backends.aiopg.AiopgConnection.transaction",
    "داتاباسيس_باكيندس_يوبج_يوبج_كونيكتيون_ريليس": "databases.backends.aiopg.AiopgConnection.release",
    "داتاباسيس_باكيندس_يوبج_يوبج_كونيكتيون_فيتش_كل": "databases.backends.aiopg.AiopgConnection.fetch_all",
    "داتاباسيس_باكيندس_يوبج_يوبج_كونيكتيون_فيتش_واحد": "databases.backends.aiopg.AiopgConnection.fetch_one",
    "داتاباسيس_باكيندس_يوبج_يوبج_كونيكتيون_كرر": "databases.backends.aiopg.AiopgConnection.iterate",
    "داتاباسيس_باكيندس_يوبج_يوبج_كونيكتيون_يكسيكوت": "databases.backends.aiopg.AiopgConnection.execute",
    "داتاباسيس_باكيندس_يوبج_يوبج_كونيكتيون_يكسيكوت_كثير": "databases.backends.aiopg.AiopgConnection.execute_many",
    "داتاباسيس_كور_ترانساكتيون": "databases.core.Transaction",
    "داتاباسيس_كور_ترانساكتيون_بدء": "databases.core.Transaction.start",
    "داتاباسيس_كور_ترانساكتيون_رولباك": "databases.core.Transaction.rollback",
    "داتاباسيس_كور_ترانساكتيون_كوميت": "databases.core.Transaction.commit",
    "داتاباسيس_كور_داتاباس": "databases.core.Database",
    "داتاباسيس_كور_داتاباس_URL": "databases.core.DatabaseURL",
    "داتاباسيس_كور_داتاباس_URL_ريبلاك": "databases.core.DatabaseURL.replace",
    "داتاباسيس_كور_داتاباس_ترانساكتيون": "databases.core.Database.transaction",
    "داتاباسيس_كور_داتاباس_ديسكونيكت": "databases.core.Database.disconnect",
    "داتاباسيس_كور_داتاباس_فورك_رولباك": "databases.core.Database.force_rollback",
    "داتاباسيس_كور_داتاباس_فيتش_فال": "databases.core.Database.fetch_val",
    "داتاباسيس_كور_داتاباس_فيتش_كل": "databases.core.Database.fetch_all",
    "داتاباسيس_كور_داتاباس_فيتش_واحد": "databases.core.Database.fetch_one",
    "داتاباسيس_كور_داتاباس_كرر": "databases.core.Database.iterate",
    "داتاباسيس_كور_داتاباس_كونيكت": "databases.core.Database.connect",
    "داتاباسيس_كور_داتاباس_كونيكتيون": "databases.core.Database.connection",
    "داتاباسيس_كور_داتاباس_يكسيكوت": "databases.core.Database.execute",
    "داتاباسيس_كور_داتاباس_يكسيكوت_كثير": "databases.core.Database.execute_many",
    "داتاباسيس_كور_كونيكتيون": "databases.core.Connection",
    "داتاباسيس_كور_كونيكتيون_ترانساكتيون": "databases.core.Connection.transaction",
    "داتاباسيس_كور_كونيكتيون_فيتش_فال": "databases.core.Connection.fetch_val",
    "داتاباسيس_كور_كونيكتيون_فيتش_كل": "databases.core.Connection.fetch_all",
    "داتاباسيس_كور_كونيكتيون_فيتش_واحد": "databases.core.Connection.fetch_one",
    "داتاباسيس_كور_كونيكتيون_كرر": "databases.core.Connection.iterate",
    "داتاباسيس_كور_كونيكتيون_يكسيكوت": "databases.core.Connection.execute",
    "داتاباسيس_كور_كونيكتيون_يكسيكوت_كثير": "databases.core.Connection.execute_many",
    "داتاباسيس_يمبورتير_يمبورت_فروم_نص": "databases.importer.import_from_string",
    "داتاباسيس_يمبورتير_يمبورت_فروم_نص_خطأ": "databases.importer.ImportFromStringError",
    "داتاباسيس_ينتيرفاسيس_ترانساكتيون_باكيند": "databases.interfaces.TransactionBackend",
    "داتاباسيس_ينتيرفاسيس_ترانساكتيون_باكيند_بدء": "databases.interfaces.TransactionBackend.start",
    "داتاباسيس_ينتيرفاسيس_ترانساكتيون_باكيند_رولباك": "databases.interfaces.TransactionBackend.rollback",
    "داتاباسيس_ينتيرفاسيس_ترانساكتيون_باكيند_كوميت": "databases.interfaces.TransactionBackend.commit",
    "داتاباسيس_ينتيرفاسيس_داتاباس_باكيند": "databases.interfaces.DatabaseBackend",
    "داتاباسيس_ينتيرفاسيس_داتاباس_باكيند_ديسكونيكت": "databases.interfaces.DatabaseBackend.disconnect",
    "داتاباسيس_ينتيرفاسيس_داتاباس_باكيند_كونيكت": "databases.interfaces.DatabaseBackend.connect",
    "داتاباسيس_ينتيرفاسيس_داتاباس_باكيند_كونيكتيون": "databases.interfaces.DatabaseBackend.connection",
    "داتاباسيس_ينتيرفاسيس_ريكورد": "databases.interfaces.Record",
    "داتاباسيس_ينتيرفاسيس_كونيكتيون_باكيند": "databases.interfaces.ConnectionBackend",
    "داتاباسيس_ينتيرفاسيس_كونيكتيون_باكيند_اكوير": "databases.interfaces.ConnectionBackend.acquire",
    "داتاباسيس_ينتيرفاسيس_كونيكتيون_باكيند_ترانساكتيون": "databases.interfaces.ConnectionBackend.transaction",
    "داتاباسيس_ينتيرفاسيس_كونيكتيون_باكيند_ريليس": "databases.interfaces.ConnectionBackend.release",
    "داتاباسيس_ينتيرفاسيس_كونيكتيون_باكيند_فيتش_فال": "databases.interfaces.ConnectionBackend.fetch_val",
    "داتاباسيس_ينتيرفاسيس_كونيكتيون_باكيند_فيتش_كل": "databases.interfaces.ConnectionBackend.fetch_all",
    "داتاباسيس_ينتيرفاسيس_كونيكتيون_باكيند_فيتش_واحد": "databases.interfaces.ConnectionBackend.fetch_one",
    "داتاباسيس_ينتيرفاسيس_كونيكتيون_باكيند_كرر": "databases.interfaces.ConnectionBackend.iterate",
    "داتاباسيس_ينتيرفاسيس_كونيكتيون_باكيند_يكسيكوت": "databases.interfaces.ConnectionBackend.execute",
    "داتاباسيس_ينتيرفاسيس_كونيكتيون_باكيند_يكسيكوت_كثير": "databases.interfaces.ConnectionBackend.execute_many",
}

DATABASES_CONSTS = {
}

IMPORT_MODULES = ['databases', 'databases.backends.aiopg', 'databases.backends.asyncmy', 'databases.backends.common.records', 'databases.backends.compilers.psycopg', 'databases.backends.dialects.psycopg', 'databases.backends.postgres', 'databases.backends.sqlite', 'databases.core', 'databases.importer', 'databases.interfaces']
IMPORT_CHECK = r"(?<![\w.])(?:databases)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATABASES_HELP = [
    "# databases - مكتبة databases للغة APL",
]

_DATABASES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _databases_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATABASES_CONSTS:
        return DATABASES_CONSTS[word]
    if word in DATABASES_FUNCS:
        return DATABASES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATABASES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATABASES_TOKEN.sub(_databases_replace, text)

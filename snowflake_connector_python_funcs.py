"""مولّد تلقائياً — مكتبة snowflake_connector_python لـ APL.

مكتبة snowflake للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية snowflake، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SNOWFLAKE_CONNECTOR_PYTHON_FUNCS = {
    "سنوفلاك_كونيكتور_أنواع_DBAPI_نوع_وبجيكت": "snowflake.connector.types.DBAPITypeObject",
    "سنوفلاك_كونيكتور_أنواع_بيناري": "snowflake.connector.types.Binary",
    "سنوفلاك_كونيكتور_أنواع_تاريخ": "snowflake.connector.types.Date",
    "سنوفلاك_كونيكتور_أنواع_تاريخ_فروم_تيكس": "snowflake.connector.types.DateFromTicks",
    "سنوفلاك_كونيكتور_أنواع_تيميستامب": "snowflake.connector.types.Timestamp",
    "سنوفلاك_كونيكتور_أنواع_تيميستامب_فروم_تيكس": "snowflake.connector.types.TimestampFromTicks",
    "سنوفلاك_كونيكتور_أنواع_وقت": "snowflake.connector.types.Time",
    "سنوفلاك_كونيكتور_أنواع_وقت_فروم_تيكس": "snowflake.connector.types.TimeFromTicks",
    "سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_خيار": "snowflake.connector.config_manager.ConfigOption",
    "سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_خيار_قيمة": "snowflake.connector.config_manager.ConfigOption.value",
    "سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_شريحة": "snowflake.connector.config_manager.ConfigSlice",
    "سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_شريحة_خيارات": "snowflake.connector.config_manager.ConfigSliceOptions",
    "سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_ماناجير": "snowflake.connector.config_manager.ConfigManager",
    "سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_ماناجير_أضف_خيار": "snowflake.connector.config_manager.ConfigManager.add_option",
    "سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_ماناجير_أضف_سوبماناجير": "snowflake.connector.config_manager.ConfigManager.add_submanager",
    "سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_ماناجير_اقرأ_إعداد": "snowflake.connector.config_manager.ConfigManager.read_config",
    "سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_ماناجير_امسح_ذاكرة_مؤقتة": "snowflake.connector.config_manager.ConfigManager.clear_cache",
    "سنوفلاك_كونيكتور_اوث_وركلود_يدينتيتي_ابي_فيديراتيد_اوثينتيكاتيون_نوع": "snowflake.connector.auth.workload_identity.ApiFederatedAuthenticationType",
    "سنوفلاك_كونيكتور_بانداس_تولس_اكتب_بانداس": "snowflake.connector.pandas_tools.write_pandas",
    "سنوفلاك_كونيكتور_بانداس_تولس_بد_وريتير": "snowflake.connector.pandas_tools.pd_writer",
    "سنوفلاك_كونيكتور_بانداس_تولس_ماك_بد_وريتير": "snowflake.connector.pandas_tools.make_pd_writer",
    "سنوفلاك_كونيكتور_توكين_ذاكرة_مؤقتة_توكين_ذاكرة_مؤقتة_باكيند": "snowflake.connector.token_cache.TokenCacheBackend",
    "سنوفلاك_كونيكتور_توكين_ذاكرة_مؤقتة_توكين_ذاكرة_مؤقتة_باكيند_احذف_باسورد": "snowflake.connector.token_cache.TokenCacheBackend.delete_password",
    "سنوفلاك_كونيكتور_توكين_ذاكرة_مؤقتة_توكين_ذاكرة_مؤقتة_باكيند_جلب_باسورد": "snowflake.connector.token_cache.TokenCacheBackend.get_password",
    "سنوفلاك_كونيكتور_توكين_ذاكرة_مؤقتة_توكين_ذاكرة_مؤقتة_باكيند_ضبط_باسورد": "snowflake.connector.token_cache.TokenCacheBackend.set_password",
    "سنوفلاك_كونيكتور_توكين_ذاكرة_مؤقتة_ضبط_توكين_ذاكرة_مؤقتة_باكيند": "snowflake.connector.token_cache.set_token_cache_backend",
    "سنوفلاك_كونيكتور_تيليميتري_تيليميتري_بيانات": "snowflake.connector.telemetry.TelemetryData",
    "سنوفلاك_كونيكتور_تيليميتري_تيليميتري_فيلد": "snowflake.connector.telemetry.TelemetryField",
    "سنوفلاك_كونيكتور_تيليميتري_تيليميتري_كلينت": "snowflake.connector.telemetry.TelemetryClient",
    "سنوفلاك_كونيكتور_تيليميتري_تيليميتري_كلينت_تري_أضف_سجل_إلى_باتش": "snowflake.connector.telemetry.TelemetryClient.try_add_log_to_batch",
    "سنوفلاك_كونيكتور_كومبات_IS_ونيكود": "snowflake.connector.compat.IS_UNICODE",
    "سنوفلاك_كونيكتور_كونستانتس_ستاتيمينت_باراميتير_اسم": "snowflake.connector.constants.StatementParameterName",
    "سنوفلاك_كونيكتور_كونستانتس_سيسيون_باراميتير_اسم": "snowflake.connector.constants.SessionParameterName",
    "سنوفلاك_كونيكتور_كونستانتس_كويري_ستاتوس": "snowflake.connector.constants.QueryStatus",
    "سنوفلاك_كونيكتور_كونيكت": "snowflake.connector.connect",
    "سنوفلاك_كونيكتور_كونيكتيون_إعداد_كونيكتيون_إعداد": "snowflake.connector.connection_config.ConnectionConfig",
    "سنوفلاك_كونيكتور_كويري_ستاتوس_كويري_ستاتوس_معلومات": "snowflake.connector.query_status.QueryStatusInfo",
    "سنوفلاك_كونيكتور_كويري_ستاتوس_كويري_ستاتوس_معلومات_هل_ان_خطأ": "snowflake.connector.query_status.QueryStatusInfo.is_an_error",
    "سنوفلاك_كونيكتور_كويري_ستاتوس_كويري_ستاتوس_معلومات_هل_ستيل_رونينج": "snowflake.connector.query_status.QueryStatusInfo.is_still_running",
    "سنوفلاك_كونيكتور_كويري_ستاتوس_كويري_ستاتوس_معلومات_هل_سوكسيس": "snowflake.connector.query_status.QueryStatusInfo.is_success",
    "سنوفلاك_كونيكتور_نتيجة_باتش_نتيجة_باتش": "snowflake.connector.result_batch.ResultBatch",
    "سنوفلاك_كونيكتور_نتيجة_باتش_نتيجة_باتش_إلى_ارو": "snowflake.connector.result_batch.ResultBatch.to_arrow",
    "سنوفلاك_كونيكتور_نتيجة_باتش_نتيجة_باتش_إلى_بانداس": "snowflake.connector.result_batch.ResultBatch.to_pandas",
    "سنوفلاك_كونيكتور_نتيجة_باتش_نتيجة_باتش_إنشاء_تكرار": "snowflake.connector.result_batch.ResultBatch.create_iter",
    "سنوفلاك_كونيكتور_نتيجة_باتش_نتيجة_باتش_بوبولات_بيانات": "snowflake.connector.result_batch.ResultBatch.populate_data",
    "سنوفلاك_كونيكتور_وقت_وتيل_جلب_وقت_ميليس": "snowflake.connector.time_util.get_time_millis",
    "سنوفلاك_كونيكتور_يرورس_إعداد_ساورك_خطأ": "snowflake.connector.errors.ConfigSourceError",
    "سنوفلاك_كونيكتور_يرورس_إعداد_ماناجير_خطأ": "snowflake.connector.errors.ConfigManagerError",
    "سنوفلاك_كونيكتور_يرورس_بروجرامينج_خطأ": "snowflake.connector.errors.ProgrammingError",
    "سنوفلاك_كونيكتور_يرورس_بيانات_خطأ": "snowflake.connector.errors.DataError",
    "سنوفلاك_كونيكتور_يرورس_خطأ": "snowflake.connector.errors.Error",
    "سنوفلاك_كونيكتور_يرورس_خطأ_افتراضي_يرورهاندلير": "snowflake.connector.errors.Error.default_errorhandler",
    "سنوفلاك_كونيكتور_يرورس_خطأ_ديتيلس": "snowflake.connector.errors.ErrorDetails",
    "سنوفلاك_كونيكتور_يرورس_خطأ_هاند_إلى_وثير_هاندلير": "snowflake.connector.errors.Error.hand_to_other_handler",
    "سنوفلاك_كونيكتور_يرورس_خطأ_يرورهاندلير_غلاف": "snowflake.connector.errors.Error.errorhandler_wrapper",
    "سنوفلاك_كونيكتور_يرورس_خطأ_يرورهاندلير_ماك_استثناء": "snowflake.connector.errors.Error.errorhandler_make_exception",
    "سنوفلاك_كونيكتور_يرورس_داتاباس_خطأ": "snowflake.connector.errors.DatabaseError",
    "سنوفلاك_كونيكتور_يرورس_ريوثينتيكاتيون_ريكويست": "snowflake.connector.errors.ReauthenticationRequest",
    "سنوفلاك_كونيكتور_يرورس_ستروكتوريد_خطأ_هاندلير": "snowflake.connector.errors.StructuredErrorHandler",
    "سنوفلاك_كونيكتور_يرورس_ميسينج_إعداد_خيار_خطأ": "snowflake.connector.errors.MissingConfigOptionError",
    "سنوفلاك_كونيكتور_يرورس_ميسينج_ديبيندينسي_خطأ": "snowflake.connector.errors.MissingDependencyError",
    "سنوفلاك_كونيكتور_يرورس_نوت_سوبورتيد_خطأ": "snowflake.connector.errors.NotSupportedError",
    "سنوفلاك_كونيكتور_يرورس_وارنينج": "snowflake.connector.errors.Warning",
    "سنوفلاك_كونيكتور_يرورس_وبيراتيونال_خطأ": "snowflake.connector.errors.OperationalError",
    "سنوفلاك_كونيكتور_يرورس_وبيراتيونال_خطأ_فروم_هتب_ريسبونس": "snowflake.connector.errors.OperationalError.from_http_response",
    "سنوفلاك_كونيكتور_يرورس_ينتيجريتي_خطأ": "snowflake.connector.errors.IntegrityError",
    "سنوفلاك_كونيكتور_يرورس_ينتيرفاك_خطأ": "snowflake.connector.errors.InterfaceError",
    "سنوفلاك_كونيكتور_يرورس_ينتيرنال_خطأ": "snowflake.connector.errors.InternalError",
    "سنوفلاك_كونيكتور_يو_بانداس_تولس_اكتب_بانداس": "snowflake.connector.aio.pandas_tools.write_pandas",
    "سنوفلاك_كونيكتور_يو_نتيجة_باتش_نتيجة_باتش": "snowflake.connector.aio.result_batch.ResultBatch",
    "سنوفلاك_كونيكتور_يو_نتيجة_باتش_نتيجة_باتش_إلى_ارو": "snowflake.connector.aio.result_batch.ResultBatch.to_arrow",
    "سنوفلاك_كونيكتور_يو_نتيجة_باتش_نتيجة_باتش_إلى_بانداس": "snowflake.connector.aio.result_batch.ResultBatch.to_pandas",
    "سنوفلاك_كونيكتور_يو_نتيجة_باتش_نتيجة_باتش_إنشاء_تكرار": "snowflake.connector.aio.result_batch.ResultBatch.create_iter",
    "سنوفلاك_كونيكتور_يو_نتيجة_باتش_نتيجة_باتش_بوبولات_بيانات": "snowflake.connector.aio.result_batch.ResultBatch.populate_data",
}

SNOWFLAKE_CONNECTOR_PYTHON_CONSTS = {
    "سنوفلاك_كونيكتور_بانداس_تولس_TYPE_تشيكينج": "snowflake.connector.pandas_tools.TYPE_CHECKING",
    "سنوفلاك_كونيكتور_توكين_ذاكرة_مؤقتة_TOKEN_CACHE_سيرفيك_NAME": "snowflake.connector.token_cache.TOKEN_CACHE_SERVICE_NAME",
    "سنوفلاك_كونيكتور_تيليميتري_تيليميتري_بيانات_FALSE": "snowflake.connector.telemetry.TelemetryData.FALSE",
    "سنوفلاك_كونيكتور_تيليميتري_تيليميتري_بيانات_TRUE": "snowflake.connector.telemetry.TelemetryData.TRUE",
    "سنوفلاك_كونيكتور_ديسكريبتيون_بلاتفورم": "snowflake.connector.description.PLATFORM",
    "سنوفلاك_كونيكتور_ديسكريبتيون_وبيراتينج_سيستيم": "snowflake.connector.description.OPERATING_SYSTEM",
    "سنوفلاك_كونيكتور_كومبات_IS_LINUX": "snowflake.connector.compat.IS_LINUX",
    "سنوفلاك_كونيكتور_كومبات_IS_MACOS": "snowflake.connector.compat.IS_MACOS",
    "سنوفلاك_كونيكتور_كومبات_IS_نوافذ": "snowflake.connector.compat.IS_WINDOWS",
    "سنوفلاك_كونيكتور_كونستانتس_ARRAY": "snowflake.connector.constants.ARRAY",
    "سنوفلاك_كونيكتور_كونستانتس_DATE": "snowflake.connector.constants.DATE",
    "سنوفلاك_كونيكتور_كونستانتس_ENV_VAR_بارتنير": "snowflake.connector.constants.ENV_VAR_PARTNER",
    "سنوفلاك_كونيكتور_كونستانتس_FILE": "snowflake.connector.constants.FILE",
    "سنوفلاك_كونيكتور_كونستانتس_FIXED": "snowflake.connector.constants.FIXED",
    "سنوفلاك_كونيكتور_كونستانتس_MAP": "snowflake.connector.constants.MAP",
    "سنوفلاك_كونيكتور_كونستانتس_REAL": "snowflake.connector.constants.REAL",
    "سنوفلاك_كونيكتور_كونستانتس_TEXT": "snowflake.connector.constants.TEXT",
    "سنوفلاك_كونيكتور_كونستانتس_TIME": "snowflake.connector.constants.TIME",
    "سنوفلاك_كونيكتور_كونستانتس_UTF8": "snowflake.connector.constants.UTF8",
    "سنوفلاك_كونيكتور_كونستانتس_بولين": "snowflake.connector.constants.BOOLEAN",
    "سنوفلاك_كونيكتور_كونستانتس_بيناري": "snowflake.connector.constants.BINARY",
    "سنوفلاك_كونيكتور_كونستانتس_تيميستامب": "snowflake.connector.constants.TIMESTAMP",
    "سنوفلاك_كونيكتور_كونستانتس_تيميستامب_LTZ": "snowflake.connector.constants.TIMESTAMP_LTZ",
    "سنوفلاك_كونيكتور_كونستانتس_تيميستامب_NTZ": "snowflake.connector.constants.TIMESTAMP_NTZ",
    "سنوفلاك_كونيكتور_كونستانتس_تيميستامب_TZ": "snowflake.connector.constants.TIMESTAMP_TZ",
    "سنوفلاك_كونيكتور_كونستانتس_جيوجرافي": "snowflake.connector.constants.GEOGRAPHY",
    "سنوفلاك_كونيكتور_كونستانتس_جيوميتري": "snowflake.connector.constants.GEOMETRY",
    "سنوفلاك_كونيكتور_كونستانتس_ستاتيمينت_باراميتير_اسم_ASYNC_يكسيكوتيون": "snowflake.connector.constants.StatementParameterName.ASYNC_EXECUTION",
    "سنوفلاك_كونيكتور_كونستانتس_ستاتيمينت_باراميتير_اسم_MULTI_ستاتيمينت_COUNT": "snowflake.connector.constants.StatementParameterName.MULTI_STATEMENT_COUNT",
    "سنوفلاك_كونيكتور_كونستانتس_ستاتيمينت_باراميتير_اسم_SKIP_وبلود_ON_كونتينت_MATCH": "snowflake.connector.constants.StatementParameterName.SKIP_UPLOAD_ON_CONTENT_MATCH",
    "سنوفلاك_كونيكتور_كونستانتس_سيسيون_باراميتير_اسم_كلينت_STAGE_ARRAY_بيندينج_ثريشولد": "snowflake.connector.constants.SessionParameterName.CLIENT_STAGE_ARRAY_BINDING_THRESHOLD",
    "سنوفلاك_كونيكتور_كونستانتس_سيسيون_باراميتير_اسم_كلينت_تيليميتري_ينابليد": "snowflake.connector.constants.SessionParameterName.CLIENT_TELEMETRY_ENABLED",
    "سنوفلاك_كونيكتور_كونستانتس_فاريانت": "snowflake.connector.constants.VARIANT",
    "سنوفلاك_كونيكتور_كونستانتس_فيكتور": "snowflake.connector.constants.VECTOR",
    "سنوفلاك_كونيكتور_كونستانتس_وبجيكت": "snowflake.connector.constants.OBJECT",
    "سنوفلاك_كونيكتور_كونستانتس_يبادريس": "snowflake.connector.constants.IPADDRESS",
    "سنوفلاك_كونيكتور_كونستانتس_ينتيرفال_DAY_TIME": "snowflake.connector.constants.INTERVAL_DAY_TIME",
    "سنوفلاك_كونيكتور_كونستانتس_ينتيرفال_YEAR_MONTH": "snowflake.connector.constants.INTERVAL_YEAR_MONTH",
    "سنوفلاك_كونيكتور_كونيكتيون_LOG_MAX_QUERY_طول": "snowflake.connector.connection.LOG_MAX_QUERY_LENGTH",
    "سنوفلاك_كونيكتور_كونيكتيون_كلينت_NAME": "snowflake.connector.connection.CLIENT_NAME",
    "سنوفلاك_كونيكتور_نتيجة_باتش_TYPE_تشيكينج": "snowflake.connector.result_batch.TYPE_CHECKING",
    "سنوفلاك_كونيكتور_يرورس_TYPE_تشيكينج": "snowflake.connector.errors.TYPE_CHECKING",
    "سنوفلاك_كونيكتور_يو_بانداس_تولس_TYPE_تشيكينج": "snowflake.connector.aio.pandas_tools.TYPE_CHECKING",
    "سنوفلاك_كونيكتور_يو_نتيجة_باتش_TYPE_تشيكينج": "snowflake.connector.aio.result_batch.TYPE_CHECKING",
}

IMPORT_MODULES = ['snowflake', 'snowflake.connector', 'snowflake.connector.aio.pandas_tools', 'snowflake.connector.aio.result_batch', 'snowflake.connector.auth.workload_identity', 'snowflake.connector.compat', 'snowflake.connector.config_manager', 'snowflake.connector.connection', 'snowflake.connector.connection_config', 'snowflake.connector.constants', 'snowflake.connector.description', 'snowflake.connector.errors', 'snowflake.connector.pandas_tools', 'snowflake.connector.query_status', 'snowflake.connector.result_batch', 'snowflake.connector.telemetry', 'snowflake.connector.time_util', 'snowflake.connector.token_cache', 'snowflake.connector.types']
IMPORT_CHECK = r"(?<![\w.])(?:snowflake)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SNOWFLAKE_CONNECTOR_PYTHON_HELP = [
    "# snowflake_connector_python - مكتبة snowflake للغة APL",
]

_SNOWFLAKE_CONNECTOR_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _snowflake_connector_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SNOWFLAKE_CONNECTOR_PYTHON_CONSTS:
        return SNOWFLAKE_CONNECTOR_PYTHON_CONSTS[word]
    if word in SNOWFLAKE_CONNECTOR_PYTHON_FUNCS:
        return SNOWFLAKE_CONNECTOR_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SNOWFLAKE_CONNECTOR_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SNOWFLAKE_CONNECTOR_PYTHON_TOKEN.sub(_snowflake_connector_python_replace, text)

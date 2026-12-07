# مكتبة snowflake_connector_python للغة APL

مكتبة snowflake للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `snowflake`.

## التثبيت

```
عمار مكتبة تحميل snowflake_connector_python
```

أو من داخل مشروعك:

```apl
استورد snowflake
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `snowflake`، فلازم تكون متسطبة:

```
pip install snowflake-connector-python
```

## الكلمات اللي بتضيفها

**118 عنصراً عربياً** (الدوال: 74، الثوابت: 44).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سنوفلاك_كونيكتور_أنواع_DBAPI_نوع_وبجيكت` | `snowflake.connector.types.DBAPITypeObject` | دالة |
| `سنوفلاك_كونيكتور_أنواع_بيناري` | `snowflake.connector.types.Binary` | دالة |
| `سنوفلاك_كونيكتور_أنواع_تاريخ` | `snowflake.connector.types.Date` | دالة |
| `سنوفلاك_كونيكتور_أنواع_تاريخ_فروم_تيكس` | `snowflake.connector.types.DateFromTicks` | دالة |
| `سنوفلاك_كونيكتور_أنواع_تيميستامب` | `snowflake.connector.types.Timestamp` | دالة |
| `سنوفلاك_كونيكتور_أنواع_تيميستامب_فروم_تيكس` | `snowflake.connector.types.TimestampFromTicks` | دالة |
| `سنوفلاك_كونيكتور_أنواع_وقت` | `snowflake.connector.types.Time` | دالة |
| `سنوفلاك_كونيكتور_أنواع_وقت_فروم_تيكس` | `snowflake.connector.types.TimeFromTicks` | دالة |
| `سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_خيار` | `snowflake.connector.config_manager.ConfigOption` | دالة |
| `سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_خيار_قيمة` | `snowflake.connector.config_manager.ConfigOption.value` | دالة |
| `سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_شريحة` | `snowflake.connector.config_manager.ConfigSlice` | دالة |
| `سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_شريحة_خيارات` | `snowflake.connector.config_manager.ConfigSliceOptions` | دالة |
| `سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_ماناجير` | `snowflake.connector.config_manager.ConfigManager` | دالة |
| `سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_ماناجير_أضف_خيار` | `snowflake.connector.config_manager.ConfigManager.add_option` | دالة |
| `سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_ماناجير_أضف_سوبماناجير` | `snowflake.connector.config_manager.ConfigManager.add_submanager` | دالة |
| `سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_ماناجير_اقرأ_إعداد` | `snowflake.connector.config_manager.ConfigManager.read_config` | دالة |
| `سنوفلاك_كونيكتور_إعداد_ماناجير_إعداد_ماناجير_امسح_ذاكرة_مؤقتة` | `snowflake.connector.config_manager.ConfigManager.clear_cache` | دالة |
| `سنوفلاك_كونيكتور_اوث_وركلود_يدينتيتي_ابي_فيديراتيد_اوثينتيكاتيون_نوع` | `snowflake.connector.auth.workload_identity.ApiFederatedAuthenticationType` | دالة |
| `سنوفلاك_كونيكتور_بانداس_تولس_اكتب_بانداس` | `snowflake.connector.pandas_tools.write_pandas` | دالة |
| `سنوفلاك_كونيكتور_بانداس_تولس_بد_وريتير` | `snowflake.connector.pandas_tools.pd_writer` | دالة |
| `سنوفلاك_كونيكتور_بانداس_تولس_ماك_بد_وريتير` | `snowflake.connector.pandas_tools.make_pd_writer` | دالة |
| `سنوفلاك_كونيكتور_توكين_ذاكرة_مؤقتة_توكين_ذاكرة_مؤقتة_باكيند` | `snowflake.connector.token_cache.TokenCacheBackend` | دالة |
| `سنوفلاك_كونيكتور_توكين_ذاكرة_مؤقتة_توكين_ذاكرة_مؤقتة_باكيند_احذف_باسورد` | `snowflake.connector.token_cache.TokenCacheBackend.delete_password` | دالة |
| `سنوفلاك_كونيكتور_توكين_ذاكرة_مؤقتة_توكين_ذاكرة_مؤقتة_باكيند_جلب_باسورد` | `snowflake.connector.token_cache.TokenCacheBackend.get_password` | دالة |
| `سنوفلاك_كونيكتور_توكين_ذاكرة_مؤقتة_توكين_ذاكرة_مؤقتة_باكيند_ضبط_باسورد` | `snowflake.connector.token_cache.TokenCacheBackend.set_password` | دالة |
| `سنوفلاك_كونيكتور_توكين_ذاكرة_مؤقتة_ضبط_توكين_ذاكرة_مؤقتة_باكيند` | `snowflake.connector.token_cache.set_token_cache_backend` | دالة |
| `سنوفلاك_كونيكتور_تيليميتري_تيليميتري_بيانات` | `snowflake.connector.telemetry.TelemetryData` | دالة |
| `سنوفلاك_كونيكتور_تيليميتري_تيليميتري_فيلد` | `snowflake.connector.telemetry.TelemetryField` | دالة |
| `سنوفلاك_كونيكتور_تيليميتري_تيليميتري_كلينت` | `snowflake.connector.telemetry.TelemetryClient` | دالة |
| `سنوفلاك_كونيكتور_تيليميتري_تيليميتري_كلينت_تري_أضف_سجل_إلى_باتش` | `snowflake.connector.telemetry.TelemetryClient.try_add_log_to_batch` | دالة |
| `سنوفلاك_كونيكتور_كومبات_IS_ونيكود` | `snowflake.connector.compat.IS_UNICODE` | دالة |
| `سنوفلاك_كونيكتور_كونستانتس_ستاتيمينت_باراميتير_اسم` | `snowflake.connector.constants.StatementParameterName` | دالة |
| `سنوفلاك_كونيكتور_كونستانتس_سيسيون_باراميتير_اسم` | `snowflake.connector.constants.SessionParameterName` | دالة |
| `سنوفلاك_كونيكتور_كونستانتس_كويري_ستاتوس` | `snowflake.connector.constants.QueryStatus` | دالة |
| `سنوفلاك_كونيكتور_كونيكت` | `snowflake.connector.connect` | دالة |
| `سنوفلاك_كونيكتور_كونيكتيون_إعداد_كونيكتيون_إعداد` | `snowflake.connector.connection_config.ConnectionConfig` | دالة |
| `سنوفلاك_كونيكتور_كويري_ستاتوس_كويري_ستاتوس_معلومات` | `snowflake.connector.query_status.QueryStatusInfo` | دالة |
| `سنوفلاك_كونيكتور_كويري_ستاتوس_كويري_ستاتوس_معلومات_هل_ان_خطأ` | `snowflake.connector.query_status.QueryStatusInfo.is_an_error` | دالة |
| `سنوفلاك_كونيكتور_كويري_ستاتوس_كويري_ستاتوس_معلومات_هل_ستيل_رونينج` | `snowflake.connector.query_status.QueryStatusInfo.is_still_running` | دالة |
| `سنوفلاك_كونيكتور_كويري_ستاتوس_كويري_ستاتوس_معلومات_هل_سوكسيس` | `snowflake.connector.query_status.QueryStatusInfo.is_success` | دالة |
| `سنوفلاك_كونيكتور_نتيجة_باتش_نتيجة_باتش` | `snowflake.connector.result_batch.ResultBatch` | دالة |
| `سنوفلاك_كونيكتور_نتيجة_باتش_نتيجة_باتش_إلى_ارو` | `snowflake.connector.result_batch.ResultBatch.to_arrow` | دالة |
| `سنوفلاك_كونيكتور_نتيجة_باتش_نتيجة_باتش_إلى_بانداس` | `snowflake.connector.result_batch.ResultBatch.to_pandas` | دالة |
| `سنوفلاك_كونيكتور_نتيجة_باتش_نتيجة_باتش_إنشاء_تكرار` | `snowflake.connector.result_batch.ResultBatch.create_iter` | دالة |
| `سنوفلاك_كونيكتور_نتيجة_باتش_نتيجة_باتش_بوبولات_بيانات` | `snowflake.connector.result_batch.ResultBatch.populate_data` | دالة |
| `سنوفلاك_كونيكتور_وقت_وتيل_جلب_وقت_ميليس` | `snowflake.connector.time_util.get_time_millis` | دالة |
| `سنوفلاك_كونيكتور_يرورس_إعداد_ساورك_خطأ` | `snowflake.connector.errors.ConfigSourceError` | دالة |
| `سنوفلاك_كونيكتور_يرورس_إعداد_ماناجير_خطأ` | `snowflake.connector.errors.ConfigManagerError` | دالة |
| `سنوفلاك_كونيكتور_يرورس_بروجرامينج_خطأ` | `snowflake.connector.errors.ProgrammingError` | دالة |
| `سنوفلاك_كونيكتور_يرورس_بيانات_خطأ` | `snowflake.connector.errors.DataError` | دالة |
| `سنوفلاك_كونيكتور_يرورس_خطأ` | `snowflake.connector.errors.Error` | دالة |
| `سنوفلاك_كونيكتور_يرورس_خطأ_افتراضي_يرورهاندلير` | `snowflake.connector.errors.Error.default_errorhandler` | دالة |
| `سنوفلاك_كونيكتور_يرورس_خطأ_ديتيلس` | `snowflake.connector.errors.ErrorDetails` | دالة |
| `سنوفلاك_كونيكتور_يرورس_خطأ_هاند_إلى_وثير_هاندلير` | `snowflake.connector.errors.Error.hand_to_other_handler` | دالة |
| `سنوفلاك_كونيكتور_يرورس_خطأ_يرورهاندلير_غلاف` | `snowflake.connector.errors.Error.errorhandler_wrapper` | دالة |
| `سنوفلاك_كونيكتور_يرورس_خطأ_يرورهاندلير_ماك_استثناء` | `snowflake.connector.errors.Error.errorhandler_make_exception` | دالة |
| `سنوفلاك_كونيكتور_يرورس_داتاباس_خطأ` | `snowflake.connector.errors.DatabaseError` | دالة |
| `سنوفلاك_كونيكتور_يرورس_ريوثينتيكاتيون_ريكويست` | `snowflake.connector.errors.ReauthenticationRequest` | دالة |
| `سنوفلاك_كونيكتور_يرورس_ستروكتوريد_خطأ_هاندلير` | `snowflake.connector.errors.StructuredErrorHandler` | دالة |
| `سنوفلاك_كونيكتور_يرورس_ميسينج_إعداد_خيار_خطأ` | `snowflake.connector.errors.MissingConfigOptionError` | دالة |
| `سنوفلاك_كونيكتور_يرورس_ميسينج_ديبيندينسي_خطأ` | `snowflake.connector.errors.MissingDependencyError` | دالة |
| `سنوفلاك_كونيكتور_يرورس_نوت_سوبورتيد_خطأ` | `snowflake.connector.errors.NotSupportedError` | دالة |
| `سنوفلاك_كونيكتور_يرورس_وارنينج` | `snowflake.connector.errors.Warning` | دالة |
| `سنوفلاك_كونيكتور_يرورس_وبيراتيونال_خطأ` | `snowflake.connector.errors.OperationalError` | دالة |
| `سنوفلاك_كونيكتور_يرورس_وبيراتيونال_خطأ_فروم_هتب_ريسبونس` | `snowflake.connector.errors.OperationalError.from_http_response` | دالة |
| `سنوفلاك_كونيكتور_يرورس_ينتيجريتي_خطأ` | `snowflake.connector.errors.IntegrityError` | دالة |
| `سنوفلاك_كونيكتور_يرورس_ينتيرفاك_خطأ` | `snowflake.connector.errors.InterfaceError` | دالة |
| `سنوفلاك_كونيكتور_يرورس_ينتيرنال_خطأ` | `snowflake.connector.errors.InternalError` | دالة |
| `سنوفلاك_كونيكتور_يو_بانداس_تولس_اكتب_بانداس` | `snowflake.connector.aio.pandas_tools.write_pandas` | دالة |
| `سنوفلاك_كونيكتور_يو_نتيجة_باتش_نتيجة_باتش` | `snowflake.connector.aio.result_batch.ResultBatch` | دالة |
| `سنوفلاك_كونيكتور_يو_نتيجة_باتش_نتيجة_باتش_إلى_ارو` | `snowflake.connector.aio.result_batch.ResultBatch.to_arrow` | دالة |
| `سنوفلاك_كونيكتور_يو_نتيجة_باتش_نتيجة_باتش_إلى_بانداس` | `snowflake.connector.aio.result_batch.ResultBatch.to_pandas` | دالة |
| `سنوفلاك_كونيكتور_يو_نتيجة_باتش_نتيجة_باتش_إنشاء_تكرار` | `snowflake.connector.aio.result_batch.ResultBatch.create_iter` | دالة |
| `سنوفلاك_كونيكتور_يو_نتيجة_باتش_نتيجة_باتش_بوبولات_بيانات` | `snowflake.connector.aio.result_batch.ResultBatch.populate_data` | دالة |
| `سنوفلاك_كونيكتور_بانداس_تولس_TYPE_تشيكينج` | `snowflake.connector.pandas_tools.TYPE_CHECKING` | ثابت |
| `سنوفلاك_كونيكتور_توكين_ذاكرة_مؤقتة_TOKEN_CACHE_سيرفيك_NAME` | `snowflake.connector.token_cache.TOKEN_CACHE_SERVICE_NAME` | ثابت |
| `سنوفلاك_كونيكتور_تيليميتري_تيليميتري_بيانات_FALSE` | `snowflake.connector.telemetry.TelemetryData.FALSE` | ثابت |
| `سنوفلاك_كونيكتور_تيليميتري_تيليميتري_بيانات_TRUE` | `snowflake.connector.telemetry.TelemetryData.TRUE` | ثابت |
| `سنوفلاك_كونيكتور_ديسكريبتيون_بلاتفورم` | `snowflake.connector.description.PLATFORM` | ثابت |
| `سنوفلاك_كونيكتور_ديسكريبتيون_وبيراتينج_سيستيم` | `snowflake.connector.description.OPERATING_SYSTEM` | ثابت |
| `سنوفلاك_كونيكتور_كومبات_IS_LINUX` | `snowflake.connector.compat.IS_LINUX` | ثابت |
| `سنوفلاك_كونيكتور_كومبات_IS_MACOS` | `snowflake.connector.compat.IS_MACOS` | ثابت |
| `سنوفلاك_كونيكتور_كومبات_IS_نوافذ` | `snowflake.connector.compat.IS_WINDOWS` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_ARRAY` | `snowflake.connector.constants.ARRAY` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_DATE` | `snowflake.connector.constants.DATE` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_ENV_VAR_بارتنير` | `snowflake.connector.constants.ENV_VAR_PARTNER` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_FILE` | `snowflake.connector.constants.FILE` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_FIXED` | `snowflake.connector.constants.FIXED` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_MAP` | `snowflake.connector.constants.MAP` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_REAL` | `snowflake.connector.constants.REAL` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_TEXT` | `snowflake.connector.constants.TEXT` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_TIME` | `snowflake.connector.constants.TIME` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_UTF8` | `snowflake.connector.constants.UTF8` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_بولين` | `snowflake.connector.constants.BOOLEAN` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_بيناري` | `snowflake.connector.constants.BINARY` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_تيميستامب` | `snowflake.connector.constants.TIMESTAMP` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_تيميستامب_LTZ` | `snowflake.connector.constants.TIMESTAMP_LTZ` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_تيميستامب_NTZ` | `snowflake.connector.constants.TIMESTAMP_NTZ` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_تيميستامب_TZ` | `snowflake.connector.constants.TIMESTAMP_TZ` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_جيوجرافي` | `snowflake.connector.constants.GEOGRAPHY` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_جيوميتري` | `snowflake.connector.constants.GEOMETRY` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_ستاتيمينت_باراميتير_اسم_ASYNC_يكسيكوتيون` | `snowflake.connector.constants.StatementParameterName.ASYNC_EXECUTION` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_ستاتيمينت_باراميتير_اسم_MULTI_ستاتيمينت_COUNT` | `snowflake.connector.constants.StatementParameterName.MULTI_STATEMENT_COUNT` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_ستاتيمينت_باراميتير_اسم_SKIP_وبلود_ON_كونتينت_MATCH` | `snowflake.connector.constants.StatementParameterName.SKIP_UPLOAD_ON_CONTENT_MATCH` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_سيسيون_باراميتير_اسم_كلينت_STAGE_ARRAY_بيندينج_ثريشولد` | `snowflake.connector.constants.SessionParameterName.CLIENT_STAGE_ARRAY_BINDING_THRESHOLD` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_سيسيون_باراميتير_اسم_كلينت_تيليميتري_ينابليد` | `snowflake.connector.constants.SessionParameterName.CLIENT_TELEMETRY_ENABLED` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_فاريانت` | `snowflake.connector.constants.VARIANT` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_فيكتور` | `snowflake.connector.constants.VECTOR` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_وبجيكت` | `snowflake.connector.constants.OBJECT` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_يبادريس` | `snowflake.connector.constants.IPADDRESS` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_ينتيرفال_DAY_TIME` | `snowflake.connector.constants.INTERVAL_DAY_TIME` | ثابت |
| `سنوفلاك_كونيكتور_كونستانتس_ينتيرفال_YEAR_MONTH` | `snowflake.connector.constants.INTERVAL_YEAR_MONTH` | ثابت |
| `سنوفلاك_كونيكتور_كونيكتيون_LOG_MAX_QUERY_طول` | `snowflake.connector.connection.LOG_MAX_QUERY_LENGTH` | ثابت |
| `سنوفلاك_كونيكتور_كونيكتيون_كلينت_NAME` | `snowflake.connector.connection.CLIENT_NAME` | ثابت |
| `سنوفلاك_كونيكتور_نتيجة_باتش_TYPE_تشيكينج` | `snowflake.connector.result_batch.TYPE_CHECKING` | ثابت |
| `سنوفلاك_كونيكتور_يرورس_TYPE_تشيكينج` | `snowflake.connector.errors.TYPE_CHECKING` | ثابت |
| `سنوفلاك_كونيكتور_يو_بانداس_تولس_TYPE_تشيكينج` | `snowflake.connector.aio.pandas_tools.TYPE_CHECKING` | ثابت |
| `سنوفلاك_كونيكتور_يو_نتيجة_باتش_TYPE_تشيكينج` | `snowflake.connector.aio.result_batch.TYPE_CHECKING` | ثابت |

# مكتبة bubop للغة APL

مكتبة bubop للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bubop`.

## التثبيت

```
عمار مكتبة تحميل bubop
```

أو من داخل مشروعك:

```apl
استورد bubop
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bubop`، فلازم تكون متسطبة:

```
pip install bubop
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 64، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوبوب_ارج_بارسير_أضف_منطقي_ارجومينت` | `bubop.arg_parser.add_bool_argument` | دالة |
| `بوبوب_بريفس_ماناجير_بريفس_ماناجير` | `bubop.prefs_manager.PrefsManager` | دالة |
| `بوبوب_بريفس_ماناجير_بريفس_ماناجير_حدّث_لاتيست` | `bubop.prefs_manager.PrefsManager.update_latest` | دالة |
| `بوبوب_بريفس_ماناجير_بريفس_ماناجير_عناصر` | `bubop.prefs_manager.PrefsManager.items` | دالة |
| `بوبوب_بريفس_ماناجير_بريفس_ماناجير_فلوش_إعداد` | `bubop.prefs_manager.PrefsManager.flush_config` | دالة |
| `بوبوب_بريفس_ماناجير_بريفس_ماناجير_قيم` | `bubop.prefs_manager.PrefsManager.values` | دالة |
| `بوبوب_بريفس_ماناجير_بريفس_ماناجير_مفاتيح` | `bubop.prefs_manager.PrefsManager.keys` | دالة |
| `بوبوب_بريفس_ماناجير_بريفس_ماناجير_يمبتي` | `bubop.prefs_manager.PrefsManager.empty` | دالة |
| `بوبوب_تسجيل_سجل_إلى_سيسلوج` | `bubop.logging.log_to_syslog` | دالة |
| `بوبوب_تسجيل_فيربوسيتي_صحيح_إلى_ستد_تسجيل_لفل` | `bubop.logging.verbosity_int_to_std_logging_lvl` | دالة |
| `بوبوب_تسجيل_فيربوسيتي_صحيح_إلى_نص` | `bubop.logging.verbosity_int_to_str` | دالة |
| `بوبوب_تسجيل_لوجورو_تقدم_سينك` | `bubop.logging.loguru_tqdm_sink` | دالة |
| `بوبوب_تسجيل_لوجورو_ضبط_فيربوسيتي` | `bubop.logging.loguru_set_verbosity` | دالة |
| `بوبوب_سيريال_بيكل_حمّل` | `bubop.serial.pickle_load` | دالة |
| `بوبوب_سيريال_بيكل_فرّغ` | `bubop.serial.pickle_dump` | دالة |
| `بوبوب_فس_جلب_فاليد_فيلينام` | `bubop.fs.get_valid_filename` | دالة |
| `بوبوب_فس_جلب_ملف_فريد_يد` | `bubop.fs.get_file_unique_id` | دالة |
| `بوبوب_فس_فاليد_دير` | `bubop.fs.valid_dir` | دالة |
| `بوبوب_فس_فاليد_مسار` | `bubop.fs.valid_path` | دالة |
| `بوبوب_فس_فاليد_ملف` | `bubop.fs.valid_file` | دالة |
| `بوبوب_فس_ملف_نوع` | `bubop.fs.FileType` | دالة |
| `بوبوب_فس_ملف_نوع_يكسيستس` | `bubop.fs.FileType.exists` | دالة |
| `بوبوب_كريبتو_اقرأ_جبج_توكين` | `bubop.crypto.read_gpg_token` | دالة |
| `بوبوب_كريبتو_اكتب_جبج_توكين` | `bubop.crypto.write_gpg_token` | دالة |
| `بوبوب_كلاسيس_كل_سوبكلاسيس` | `bubop.classes.all_subclasses` | دالة |
| `بوبوب_كلي_تشيك_ريكويريد_موتوالي_يكسكلوسيف` | `bubop.cli.check_required_mutually_exclusive` | دالة |
| `بوبوب_كلي_تشيك_وبتيونال_موتوالي_يكسكلوسيف` | `bubop.cli.check_optional_mutually_exclusive` | دالة |
| `بوبوب_كومون_دير_كومون_دير` | `bubop.common_dir.CommonDir` | دالة |
| `بوبوب_كومون_دير_كومون_دير_إعداد` | `bubop.common_dir.CommonDir.config` | دالة |
| `بوبوب_كومون_دير_كومون_دير_ذاكرة_مؤقتة` | `bubop.common_dir.CommonDir.cache` | دالة |
| `بوبوب_كومون_دير_كومون_دير_شار` | `bubop.common_dir.CommonDir.share` | دالة |
| `بوبوب_ميسك_جلب_وبجيكت_فريد_اسم` | `bubop.misc.get_object_unique_name` | دالة |
| `بوبوب_ميسك_كسور` | `bubop.misc.xor` | دالة |
| `بوبوب_نص_جلب_عشوائي_نص` | `bubop.string.get_random_string` | دالة |
| `بوبوب_نص_فورمات_قائمة` | `bubop.string.format_list` | دالة |
| `بوبوب_نص_فورمات_قاموس` | `bubop.string.format_dict` | دالة |
| `بوبوب_نص_كاميل_كاس_إلى_داشيد` | `bubop.string.camel_case_to_dashed` | دالة |
| `بوبوب_نص_نون_يمبتي` | `bubop.string.non_empty` | دالة |
| `بوبوب_وقت_اسوم_لوكال_تز_يف_لاشيء` | `bubop.time.assume_local_tz_if_none` | دالة |
| `بوبوب_وقت_بارس_تاريخ_ووقت` | `bubop.time.parse_datetime` | دالة |
| `بوبوب_وقت_جلب_تاريخ_ووقت_وب_إلى` | `bubop.time.get_datetime_up_to` | دالة |
| `بوبوب_وقت_فورمات_تاريخ_ووقت_تز` | `bubop.time.format_datetime_tz` | دالة |
| `بوبوب_وقت_هل_سام_تاريخ_ووقت` | `bubop.time.is_same_datetime` | دالة |
| `بوبوب_وقت_وقت_بيريود` | `bubop.time.TimePeriod` | دالة |
| `بوبوب_وقت_وقت_بيريود_لوير_إلى_ثيس` | `bubop.time.TimePeriod.lower_to_this` | دالة |
| `بوبوب_وقت_وقت_بيريود_لوير_ور_يكوال_إلى_ثيس` | `bubop.time.TimePeriod.lower_or_equal_to_this` | دالة |
| `بوبوب_وقت_وقت_بيريود_هيغير_إلى_ثيس` | `bubop.time.TimePeriod.higher_to_this` | دالة |
| `بوبوب_وقت_وقت_بيريود_هيغير_ور_يكوال_إلى_ثيس` | `bubop.time.TimePeriod.higher_or_equal_to_this` | دالة |
| `بوبوب_يكسيبتيونس_N_خيارات_ريكويريد` | `bubop.exceptions.NOptionsRequired` | دالة |
| `بوبوب_يكسيبتيونس_ابليكاتيون_نوت_ينستاليد` | `bubop.exceptions.ApplicationNotInstalled` | دالة |
| `بوبوب_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `bubop.exceptions.AuthenticationError` | دالة |
| `بوبوب_يكسيبتيونس_بالضبط_1_خيار_ريكويريد` | `bubop.exceptions.Exactly1OptionRequired` | دالة |
| `بوبوب_يكسيبتيونس_بالضبط_N_خيارات_ريكويريد` | `bubop.exceptions.ExactlyNOptionsRequired` | دالة |
| `بوبوب_يكسيبتيونس_تو_شالو_ستاك_خطأ` | `bubop.exceptions.TooShallowStackError` | دالة |
| `بوبوب_يكسيبتيونس_عند_ليست_N_خيارات_ريكويريد` | `bubop.exceptions.AtLeastNOptionsRequired` | دالة |
| `بوبوب_يكسيبتيونس_كلي_ينكومباتيبل_خيارات_خطأ` | `bubop.exceptions.CliIncompatibleOptionsError` | دالة |
| `بوبوب_يكسيبتيونس_نو_سوتش_ملف_ور_ديريكتوري_خطأ` | `bubop.exceptions.NoSuchFileOrDirectoryError` | دالة |
| `بوبوب_يكسيبتيونس_نوت_يناوغ_ارجومينتس_خطأ` | `bubop.exceptions.NotEnoughArgumentsError` | دالة |
| `بوبوب_يكسيبتيونس_وبيراتينج_سيستيم_نوت_سوبورتيد_خطأ` | `bubop.exceptions.OperatingSystemNotSupportedError` | دالة |
| `بوبوب_يكسيت_هوكس_يكسيت_هوكس` | `bubop.exit_hooks.ExitHooks` | دالة |
| `بوبوب_يكسيت_هوكس_يكسيت_هوكس_ريجيستير` | `bubop.exit_hooks.ExitHooks.register` | دالة |
| `بوبوب_يكسيت_هوكس_يكسيت_هوكس_يكسك_هاندلير` | `bubop.exit_hooks.ExitHooks.exc_handler` | دالة |
| `بوبوب_يكسيت_هوكس_يكسيت_هوكس_يكسيت` | `bubop.exit_hooks.ExitHooks.exit` | دالة |
| `بوبوب_ينسبيكت_ينسبيكت_فار_اسم` | `bubop.inspect.inspect_var_name` | دالة |

"""مولّد تلقائياً — مكتبة bubop لـ APL.

مكتبة bubop للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bubop، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BUBOP_FUNCS = {
    "بوبوب_ارج_بارسير_أضف_منطقي_ارجومينت": "bubop.arg_parser.add_bool_argument",
    "بوبوب_بريفس_ماناجير_بريفس_ماناجير": "bubop.prefs_manager.PrefsManager",
    "بوبوب_بريفس_ماناجير_بريفس_ماناجير_حدّث_لاتيست": "bubop.prefs_manager.PrefsManager.update_latest",
    "بوبوب_بريفس_ماناجير_بريفس_ماناجير_عناصر": "bubop.prefs_manager.PrefsManager.items",
    "بوبوب_بريفس_ماناجير_بريفس_ماناجير_فلوش_إعداد": "bubop.prefs_manager.PrefsManager.flush_config",
    "بوبوب_بريفس_ماناجير_بريفس_ماناجير_قيم": "bubop.prefs_manager.PrefsManager.values",
    "بوبوب_بريفس_ماناجير_بريفس_ماناجير_مفاتيح": "bubop.prefs_manager.PrefsManager.keys",
    "بوبوب_بريفس_ماناجير_بريفس_ماناجير_يمبتي": "bubop.prefs_manager.PrefsManager.empty",
    "بوبوب_تسجيل_سجل_إلى_سيسلوج": "bubop.logging.log_to_syslog",
    "بوبوب_تسجيل_فيربوسيتي_صحيح_إلى_ستد_تسجيل_لفل": "bubop.logging.verbosity_int_to_std_logging_lvl",
    "بوبوب_تسجيل_فيربوسيتي_صحيح_إلى_نص": "bubop.logging.verbosity_int_to_str",
    "بوبوب_تسجيل_لوجورو_تقدم_سينك": "bubop.logging.loguru_tqdm_sink",
    "بوبوب_تسجيل_لوجورو_ضبط_فيربوسيتي": "bubop.logging.loguru_set_verbosity",
    "بوبوب_سيريال_بيكل_حمّل": "bubop.serial.pickle_load",
    "بوبوب_سيريال_بيكل_فرّغ": "bubop.serial.pickle_dump",
    "بوبوب_فس_جلب_فاليد_فيلينام": "bubop.fs.get_valid_filename",
    "بوبوب_فس_جلب_ملف_فريد_يد": "bubop.fs.get_file_unique_id",
    "بوبوب_فس_فاليد_دير": "bubop.fs.valid_dir",
    "بوبوب_فس_فاليد_مسار": "bubop.fs.valid_path",
    "بوبوب_فس_فاليد_ملف": "bubop.fs.valid_file",
    "بوبوب_فس_ملف_نوع": "bubop.fs.FileType",
    "بوبوب_فس_ملف_نوع_يكسيستس": "bubop.fs.FileType.exists",
    "بوبوب_كريبتو_اقرأ_جبج_توكين": "bubop.crypto.read_gpg_token",
    "بوبوب_كريبتو_اكتب_جبج_توكين": "bubop.crypto.write_gpg_token",
    "بوبوب_كلاسيس_كل_سوبكلاسيس": "bubop.classes.all_subclasses",
    "بوبوب_كلي_تشيك_ريكويريد_موتوالي_يكسكلوسيف": "bubop.cli.check_required_mutually_exclusive",
    "بوبوب_كلي_تشيك_وبتيونال_موتوالي_يكسكلوسيف": "bubop.cli.check_optional_mutually_exclusive",
    "بوبوب_كومون_دير_كومون_دير": "bubop.common_dir.CommonDir",
    "بوبوب_كومون_دير_كومون_دير_إعداد": "bubop.common_dir.CommonDir.config",
    "بوبوب_كومون_دير_كومون_دير_ذاكرة_مؤقتة": "bubop.common_dir.CommonDir.cache",
    "بوبوب_كومون_دير_كومون_دير_شار": "bubop.common_dir.CommonDir.share",
    "بوبوب_ميسك_جلب_وبجيكت_فريد_اسم": "bubop.misc.get_object_unique_name",
    "بوبوب_ميسك_كسور": "bubop.misc.xor",
    "بوبوب_نص_جلب_عشوائي_نص": "bubop.string.get_random_string",
    "بوبوب_نص_فورمات_قائمة": "bubop.string.format_list",
    "بوبوب_نص_فورمات_قاموس": "bubop.string.format_dict",
    "بوبوب_نص_كاميل_كاس_إلى_داشيد": "bubop.string.camel_case_to_dashed",
    "بوبوب_نص_نون_يمبتي": "bubop.string.non_empty",
    "بوبوب_وقت_اسوم_لوكال_تز_يف_لاشيء": "bubop.time.assume_local_tz_if_none",
    "بوبوب_وقت_بارس_تاريخ_ووقت": "bubop.time.parse_datetime",
    "بوبوب_وقت_جلب_تاريخ_ووقت_وب_إلى": "bubop.time.get_datetime_up_to",
    "بوبوب_وقت_فورمات_تاريخ_ووقت_تز": "bubop.time.format_datetime_tz",
    "بوبوب_وقت_هل_سام_تاريخ_ووقت": "bubop.time.is_same_datetime",
    "بوبوب_وقت_وقت_بيريود": "bubop.time.TimePeriod",
    "بوبوب_وقت_وقت_بيريود_لوير_إلى_ثيس": "bubop.time.TimePeriod.lower_to_this",
    "بوبوب_وقت_وقت_بيريود_لوير_ور_يكوال_إلى_ثيس": "bubop.time.TimePeriod.lower_or_equal_to_this",
    "بوبوب_وقت_وقت_بيريود_هيغير_إلى_ثيس": "bubop.time.TimePeriod.higher_to_this",
    "بوبوب_وقت_وقت_بيريود_هيغير_ور_يكوال_إلى_ثيس": "bubop.time.TimePeriod.higher_or_equal_to_this",
    "بوبوب_يكسيبتيونس_N_خيارات_ريكويريد": "bubop.exceptions.NOptionsRequired",
    "بوبوب_يكسيبتيونس_ابليكاتيون_نوت_ينستاليد": "bubop.exceptions.ApplicationNotInstalled",
    "بوبوب_يكسيبتيونس_اوثينتيكاتيون_خطأ": "bubop.exceptions.AuthenticationError",
    "بوبوب_يكسيبتيونس_بالضبط_1_خيار_ريكويريد": "bubop.exceptions.Exactly1OptionRequired",
    "بوبوب_يكسيبتيونس_بالضبط_N_خيارات_ريكويريد": "bubop.exceptions.ExactlyNOptionsRequired",
    "بوبوب_يكسيبتيونس_تو_شالو_ستاك_خطأ": "bubop.exceptions.TooShallowStackError",
    "بوبوب_يكسيبتيونس_عند_ليست_N_خيارات_ريكويريد": "bubop.exceptions.AtLeastNOptionsRequired",
    "بوبوب_يكسيبتيونس_كلي_ينكومباتيبل_خيارات_خطأ": "bubop.exceptions.CliIncompatibleOptionsError",
    "بوبوب_يكسيبتيونس_نو_سوتش_ملف_ور_ديريكتوري_خطأ": "bubop.exceptions.NoSuchFileOrDirectoryError",
    "بوبوب_يكسيبتيونس_نوت_يناوغ_ارجومينتس_خطأ": "bubop.exceptions.NotEnoughArgumentsError",
    "بوبوب_يكسيبتيونس_وبيراتينج_سيستيم_نوت_سوبورتيد_خطأ": "bubop.exceptions.OperatingSystemNotSupportedError",
    "بوبوب_يكسيت_هوكس_يكسيت_هوكس": "bubop.exit_hooks.ExitHooks",
    "بوبوب_يكسيت_هوكس_يكسيت_هوكس_ريجيستير": "bubop.exit_hooks.ExitHooks.register",
    "بوبوب_يكسيت_هوكس_يكسيت_هوكس_يكسك_هاندلير": "bubop.exit_hooks.ExitHooks.exc_handler",
    "بوبوب_يكسيت_هوكس_يكسيت_هوكس_يكسيت": "bubop.exit_hooks.ExitHooks.exit",
    "بوبوب_ينسبيكت_ينسبيكت_فار_اسم": "bubop.inspect.inspect_var_name",
}

BUBOP_CONSTS = {
}

IMPORT_MODULES = ['bubop', 'bubop.arg_parser', 'bubop.classes', 'bubop.cli', 'bubop.common_dir', 'bubop.crypto', 'bubop.exceptions', 'bubop.exit_hooks', 'bubop.fs', 'bubop.inspect', 'bubop.logging', 'bubop.misc', 'bubop.prefs_manager', 'bubop.serial', 'bubop.string', 'bubop.time']
IMPORT_CHECK = r"(?<![\w.])(?:bubop)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BUBOP_HELP = [
    "# bubop - مكتبة bubop للغة APL",
]

_BUBOP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bubop_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BUBOP_CONSTS:
        return BUBOP_CONSTS[word]
    if word in BUBOP_FUNCS:
        return BUBOP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BUBOP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BUBOP_TOKEN.sub(_bubop_replace, text)

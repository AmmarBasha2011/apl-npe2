"""مولّد تلقائياً — مكتبة npe2 لـ APL.

مكتبة npe2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية npe2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NPE2_FUNCS = {
    "نب_2_أنواع_اري_ليك": "npe2.types.ArrayLike",
    "نب_2_بلوجين_ماناجير_تكرار_ثيميس": "npe2.plugin_manager.iter_themes",
    "نب_2_بلوجين_ماناجير_تكرار_عينة_بيانات": "npe2.plugin_manager.iter_sample_data",
    "نب_2_بلوجين_ماناجير_تكرار_كومباتيبل_ريديرس": "npe2.plugin_manager.iter_compatible_readers",
    "نب_2_بلوجين_ماناجير_تكرار_كومباتيبل_وريتيرس": "npe2.plugin_manager.iter_compatible_writers",
    "نب_2_بلوجين_ماناجير_تكرار_مانيفيستس": "npe2.plugin_manager.iter_manifests",
    "نب_2_بلوجين_ماناجير_تكرار_مينو": "npe2.plugin_manager.iter_menu",
    "نب_2_بلوجين_ماناجير_تكرار_ويدجيتس": "npe2.plugin_manager.iter_widgets",
    "نب_2_بلوجين_ماناجير_جلب_سوبمينو": "npe2.plugin_manager.get_submenu",
    "نب_2_بلوجين_ماناجير_جلب_شيميد_بلوجينس": "npe2.plugin_manager.get_shimmed_plugins",
    "نب_2_بلوجين_ماناجير_جلب_كوماند": "npe2.plugin_manager.get_command",
    "نب_2_بلوجين_ماناجير_جلب_كونتيكست": "npe2.plugin_manager.get_context",
    "نب_2_بلوجين_ماناجير_جلب_مانيفيست": "npe2.plugin_manager.get_manifest",
    "نب_2_بلوجين_ماناجير_جلب_وريتير": "npe2.plugin_manager.get_writer",
    "نب_2_بلوجين_ماناجير_ديسابل": "npe2.plugin_manager.disable",
    "نب_2_بلوجين_ماناجير_ديسكوفير": "npe2.plugin_manager.discover",
    "نب_2_بلوجين_ماناجير_ريجيستير": "npe2.plugin_manager.register",
    "نب_2_بلوجين_ماناجير_عطّل": "npe2.plugin_manager.deactivate",
    "نب_2_بلوجين_ماناجير_فعّل": "npe2.plugin_manager.activate",
    "نب_2_بلوجين_ماناجير_فهرس_نب_1_ادابتيرس": "npe2.plugin_manager.index_npe1_adapters",
    "نب_2_بلوجين_ماناجير_قاموس": "npe2.plugin_manager.dict",
    "نب_2_بلوجين_ماناجير_مينوس": "npe2.plugin_manager.menus",
    "نب_2_بلوجين_ماناجير_هل_ديسابليد": "npe2.plugin_manager.is_disabled",
    "نب_2_بلوجين_ماناجير_ونريجيستير": "npe2.plugin_manager.unregister",
    "نب_2_بلوجين_ماناجير_ينابل": "npe2.plugin_manager.enable",
    "نب_2_بلوجين_ماناجير_ينستانك": "npe2.plugin_manager.instance",
    "نب_2_كلي_بارس": "npe2.cli.parse",
    "نب_2_كلي_ذاكرة_مؤقتة": "npe2.cli.cache",
    "نب_2_كلي_فاليدات": "npe2.cli.validate",
    "نب_2_كلي_فورمات": "npe2.cli.Format",
    "نب_2_كلي_فيتش": "npe2.cli.fetch",
    "نب_2_كلي_قائمة": "npe2.cli.list_",
    "نب_2_كلي_قائمة_فورمات": "npe2.cli.ListFormat",
    "نب_2_كلي_كومبيل": "npe2.cli.compile",
    "نب_2_كلي_كونفيرت": "npe2.cli.convert",
    "نب_2_كلي_مين": "npe2.cli.main",
    "نب_2_مانيفيست_ستشيما_بلوجين_مانيفيست": "npe2.manifest.schema.PluginManifest",
    "نب_2_مانيفيست_ستشيما_بلوجين_مانيفيست_جسون": "npe2.manifest.schema.PluginManifest.json",
    "نب_2_مانيفيست_ستشيما_بلوجين_مانيفيست_ديسكوفير": "npe2.manifest.schema.PluginManifest.discover",
    "نب_2_مانيفيست_ستشيما_بلوجين_مانيفيست_فاليدات_يمبورتس": "npe2.manifest.schema.PluginManifest.validate_imports",
    "نب_2_مانيفيست_ستشيما_بلوجين_مانيفيست_فروم_ديستريبوتيون": "npe2.manifest.schema.PluginManifest.from_distribution",
    "نب_2_مانيفيست_ستشيما_بلوجين_مانيفيست_موديل_بوست_ينيت": "npe2.manifest.schema.PluginManifest.model_post_init",
    "نب_2_مانيفيست_ستشيما_ديسكوفير_ريسولتس": "npe2.manifest.schema.DiscoverResults",
    "نب_2_مانيفيست_ستشيما_ديسكوفيري_بلوكيد": "npe2.manifest.schema.discovery_blocked",
    "نب_2_مانيفيست_ستشيما_كاتيجوري": "npe2.manifest.schema.Category",
    "نب_2_مانيفيست_وتيلس_ديب_حدّث": "npe2.manifest.utils.deep_update",
    "نب_2_مانيفيست_وتيلس_ساف_مفتاح": "npe2.manifest.utils.safe_key",
    "نب_2_مانيفيست_وتيلس_ف_1_إلى_ف_2": "npe2.manifest.utils.v1_to_v2",
    "نب_2_مانيفيست_وتيلس_ف_2_إلى_ف_1": "npe2.manifest.utils.v2_to_v1",
    "نب_2_مانيفيست_وتيلس_فيرسيون": "npe2.manifest.utils.Version",
    "نب_2_مانيفيست_وتيلس_فيرسيون_إلى_صف": "npe2.manifest.utils.Version.to_tuple",
    "نب_2_مانيفيست_وتيلس_فيرسيون_بارس": "npe2.manifest.utils.Version.parse",
    "نب_2_مانيفيست_وتيلس_ميرج_كونتريبوتيونس": "npe2.manifest.utils.merge_contributions",
    "نب_2_مانيفيست_وتيلس_ميرج_مانيفيستس": "npe2.manifest.utils.merge_manifests",
    "نب_2_مانيفيست_وتيلس_يكسيكوتابل": "npe2.manifest.utils.Executable",
    "نب_2_مانيفيست_وتيلس_يكسيكوتابل_جلب_كالابل": "npe2.manifest.utils.Executable.get_callable",
    "نب_2_مانيفيست_وتيلس_يكسيكوتابل_موديل_بوست_ينيت": "npe2.manifest.utils.Executable.model_post_init",
    "نب_2_مانيفيست_وتيلس_يكسيكوتابل_يكسيك": "npe2.manifest.utils.Executable.exec",
    "نب_2_مانيفيست_وتيلس_يمبورت_بيثون_اسم": "npe2.manifest.utils.import_python_name",
    "نب_2_يمبليمينتس_عند_عطّل": "npe2.implements.on_deactivate",
    "نب_2_يمبليمينتس_عند_فعّل": "npe2.implements.on_activate",
    "نب_2_يو_وتيلس_اقرأ": "npe2.io_utils.read",
    "نب_2_يو_وتيلس_اقرأ_جلب_ريدير": "npe2.io_utils.read_get_reader",
    "نب_2_يو_وتيلس_اكتب": "npe2.io_utils.write",
    "نب_2_يو_وتيلس_اكتب_جلب_وريتير": "npe2.io_utils.write_get_writer",
}

NPE2_CONSTS = {
    "نب_2_أنواع_TYPE_تشيكينج": "npe2.types.TYPE_CHECKING",
    "نب_2_كلي_TYPE_تشيكينج": "npe2.cli.TYPE_CHECKING",
    "نب_2_كلي_سينتاكس_THME": "npe2.cli.SYNTAX_THME",
    "نب_2_كلي_سينتاكس_باكجراوند": "npe2.cli.SYNTAX_BACKGROUND",
    "نب_2_مانيفيست_ENTRY_POINT": "npe2.manifest.ENTRY_POINT",
    "نب_2_مانيفيست_ستشيما_ENTRY_POINT": "npe2.manifest.schema.ENTRY_POINT",
    "نب_2_مانيفيست_ستشيما_NPE1_ENTRY_POINT": "npe2.manifest.schema.NPE1_ENTRY_POINT",
    "نب_2_مانيفيست_ستشيما_ستشيما_فيرسيون": "npe2.manifest.schema.SCHEMA_VERSION",
    "نب_2_مانيفيست_ستشيما_كاتيجوري_IO": "npe2.manifest.schema.Category.IO",
    "نب_2_مانيفيست_وتيلس_SHIM_NAME_بريفيكس": "npe2.manifest.utils.SHIM_NAME_PREFIX",
    "نب_2_مانيفيست_وتيلس_TYPE_تشيكينج": "npe2.manifest.utils.TYPE_CHECKING",
    "نب_2_يمبليمينتس_CHECK_ARGS_PARAM": "npe2.implements.CHECK_ARGS_PARAM",
    "نب_2_يو_وتيلس_TYPE_تشيكينج": "npe2.io_utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['npe2', 'npe2.cli', 'npe2.implements', 'npe2.io_utils', 'npe2.manifest', 'npe2.manifest.schema', 'npe2.manifest.utils', 'npe2.plugin_manager', 'npe2.types']
IMPORT_CHECK = r"(?<![\w.])(?:npe2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NPE2_HELP = [
    "# npe2 - مكتبة npe2 للغة APL",
]

_NPE2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _npe2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NPE2_CONSTS:
        return NPE2_CONSTS[word]
    if word in NPE2_FUNCS:
        return NPE2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NPE2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NPE2_TOKEN.sub(_npe2_replace, text)

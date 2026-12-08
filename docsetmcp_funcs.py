"""مولّد تلقائياً — مكتبة docsetmcp لـ APL.

مكتبة docsetmcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية docsetmcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOCSETMCP_FUNCS = {
    "دوكسيتمكب_أنواع_ابل_بلاتفورم": "docsetmcp.types.ApplePlatform",
    "دوكسيتمكب_أنواع_ابل_دوكومينتاتيون": "docsetmcp.types.AppleDocumentation",
    "دوكسيتمكب_أنواع_ابل_ديسكوسيون_سيكتيون": "docsetmcp.types.AppleDiscussionSection",
    "دوكسيتمكب_أنواع_ابل_ميتاداتا": "docsetmcp.types.AppleMetadata",
    "دوكسيتمكب_أنواع_افتراضي_إعداد": "docsetmcp.types.DefaultConfig",
    "دوكسيتمكب_أنواع_بروسيسيد_دوكسيت_إعداد": "docsetmcp.types.ProcessedDocsetConfig",
    "دوكسيتمكب_أنواع_بروسيسيد_لانجواج_إعداد": "docsetmcp.types.ProcessedLanguageConfig",
    "دوكسيتمكب_أنواع_دوكسيت_إعداد": "docsetmcp.types.DocsetConfig",
    "دوكسيتمكب_أنواع_دوكسيت_معلومات": "docsetmcp.types.DocsetInfo",
    "دوكسيتمكب_أنواع_ريكويريد_دوكسيت_فيلدس": "docsetmcp.types.RequiredDocsetFields",
    "دوكسيتمكب_أنواع_كونتينت_عنصر": "docsetmcp.types.ContentItem",
    "دوكسيتمكب_أنواع_لانجواج_إعداد": "docsetmcp.types.LanguageConfig",
    "دوكسيتمكب_أنواع_وبتيونال_دوكسيت_فيلدس": "docsetmcp.types.OptionalDocsetFields",
    "دوكسيتمكب_إعداد_لودير_إعداد_لودير": "docsetmcp.config_loader.ConfigLoader",
    "دوكسيتمكب_إعداد_لودير_إعداد_لودير_حمّل_إعداد": "docsetmcp.config_loader.ConfigLoader.load_config",
    "دوكسيتمكب_إعداد_لودير_إعداد_لودير_حمّل_كل_كونفيجس": "docsetmcp.config_loader.ConfigLoader.load_all_configs",
    "دوكسيتمكب_إعداد_لودير_إنشاء_سيمبليفيد_إعداد": "docsetmcp.config_loader.create_simplified_config",
}

DOCSETMCP_CONSTS = {
}

IMPORT_MODULES = ['docsetmcp', 'docsetmcp.config_loader', 'docsetmcp.types']
IMPORT_CHECK = r"(?<![\w.])(?:docsetmcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOCSETMCP_HELP = [
    "# docsetmcp - مكتبة docsetmcp للغة APL",
]

_DOCSETMCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _docsetmcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOCSETMCP_CONSTS:
        return DOCSETMCP_CONSTS[word]
    if word in DOCSETMCP_FUNCS:
        return DOCSETMCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOCSETMCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOCSETMCP_TOKEN.sub(_docsetmcp_replace, text)

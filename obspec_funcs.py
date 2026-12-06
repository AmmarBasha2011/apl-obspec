"""مولّد تلقائياً — مكتبة obspec لـ APL.

مكتبة obspec للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية obspec، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OBSPEC_FUNCS = {
    "وبسبيك_يكسيبتيونس_أساس_خطأ": "obspec.exceptions.BaseError",
    "وبسبيك_يكسيبتيونس_الريدي_يكسيستس_خطأ": "obspec.exceptions.AlreadyExistsError",
    "وبسبيك_يكسيبتيونس_بريكونديتيون_خطأ": "obspec.exceptions.PreconditionError",
    "وبسبيك_يكسيبتيونس_بيرميسيون_دينيد_خطأ": "obspec.exceptions.PermissionDeniedError",
    "وبسبيك_يكسيبتيونس_طبّق_استثناء": "obspec.exceptions.map_exception",
    "وبسبيك_يكسيبتيونس_نوت_سوبورتيد_خطأ": "obspec.exceptions.NotSupportedError",
    "وبسبيك_يكسيبتيونس_نوت_فاوند_خطأ": "obspec.exceptions.NotFoundError",
    "وبسبيك_يكسيبتيونس_نوت_موديفيد_خطأ": "obspec.exceptions.NotModifiedError",
    "وبسبيك_يكسيبتيونس_نوت_يمبليمينتيد_خطأ": "obspec.exceptions.NotImplementedError",
    "وبسبيك_يكسيبتيونس_وناوثينتيكاتيد_خطأ": "obspec.exceptions.UnauthenticatedError",
    "وبسبيك_يكسيبتيونس_ينفاليد_مسار_خطأ": "obspec.exceptions.InvalidPathError",
}

OBSPEC_CONSTS = {
}

IMPORT_MODULES = ['obspec', 'obspec.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:obspec)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OBSPEC_HELP = [
    "# obspec - مكتبة obspec للغة APL",
]

_OBSPEC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _obspec_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OBSPEC_CONSTS:
        return OBSPEC_CONSTS[word]
    if word in OBSPEC_FUNCS:
        return OBSPEC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OBSPEC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OBSPEC_TOKEN.sub(_obspec_replace, text)

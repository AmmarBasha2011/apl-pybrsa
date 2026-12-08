"""مولّد تلقائياً — مكتبة pybrsa لـ APL.

مكتبة pybrsa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pybrsa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYBRSA_FUNCS = {
    "بيبرسا_معلومات_قائمة_تابليس": "pybrsa.info.list_tables",
    "بيبرسا_معلومات_قائمة_جراوبس": "pybrsa.info.list_groups",
    "بيبرسا_معلومات_قائمة_سيتيس": "pybrsa.info.list_cities",
    "بيبرسا_وتيلس_بارس_جسون": "pybrsa.utils.parse_json",
    "بيبرسا_وتيلس_بلاكا_إلى_سيتي": "pybrsa.utils.plaka_to_city",
    "بيبرسا_يو_تيمبفيل_أساس": "pybrsa.io.tempfile_base",
    "بيبرسا_يو_ساف_بيانات": "pybrsa.io.save_data",
}

PYBRSA_CONSTS = {
}

IMPORT_MODULES = ['pybrsa', 'pybrsa.fetch_bddk', 'pybrsa.fetch_finturk', 'pybrsa.info', 'pybrsa.io', 'pybrsa.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pybrsa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYBRSA_HELP = [
    "# pybrsa - مكتبة pybrsa للغة APL",
]

_PYBRSA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pybrsa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYBRSA_CONSTS:
        return PYBRSA_CONSTS[word]
    if word in PYBRSA_FUNCS:
        return PYBRSA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYBRSA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYBRSA_TOKEN.sub(_pybrsa_replace, text)

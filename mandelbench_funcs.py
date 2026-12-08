"""مولّد تلقائياً — مكتبة mandelbench لـ APL.

مكتبة mandelbench للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mandelbench، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MANDELBENCH_FUNCS = {
    "مانديلبينتش_اب_اس_أرقام": "mandelbench.app.as_numbers",
    "مانديلبينتش_اب_جوي": "mandelbench.app.gui",
    "مانديلبينتش_اب_ضبط_ماكوس_دوك_يكون": "mandelbench.app.set_macos_dock_icon",
    "مانديلبينتش_اب_فولو_نيوير_فيرسيون": "mandelbench.app.follow_newer_version",
    "مانديلبينتش_اب_مين": "mandelbench.app.main",
    "مانديلبينتش_اب_نيوير_فيرسيون": "mandelbench.app.NewerVersion",
    "مانديلبينتش_اب_نيوير_فيرسيون_نوت": "mandelbench.app.newer_version_note",
}

MANDELBENCH_CONSTS = {
    "مانديلبينتش_اب_INI_فيلينام": "mandelbench.app.INI_FILENAME",
    "مانديلبينتش_اب_PYPI_URL": "mandelbench.app.PYPI_URL",
}

IMPORT_MODULES = ['mandelbench', 'mandelbench.app']
IMPORT_CHECK = r"(?<![\w.])(?:mandelbench)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MANDELBENCH_HELP = [
    "# mandelbench - مكتبة mandelbench للغة APL",
]

_MANDELBENCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mandelbench_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MANDELBENCH_CONSTS:
        return MANDELBENCH_CONSTS[word]
    if word in MANDELBENCH_FUNCS:
        return MANDELBENCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MANDELBENCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MANDELBENCH_TOKEN.sub(_mandelbench_replace, text)

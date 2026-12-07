"""مولّد تلقائياً — مكتبة molecule_multipass لـ APL.

مكتبة molecule_multipass للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية molecule_multipass، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOLECULE_MULTIPASS_FUNCS = {
    "موليكول_مولتيباس_دريفير_مولتيباس": "molecule_multipass.driver.Multipass",
    "موليكول_مولتيباس_دريفير_مولتيباس_انسيبل_كونيكتيون_خيارات": "molecule_multipass.driver.Multipass.ansible_connection_options",
    "موليكول_مولتيباس_دريفير_مولتيباس_تيمبلات_دير": "molecule_multipass.driver.Multipass.template_dir",
    "موليكول_مولتيباس_دريفير_مولتيباس_سانيتي_تشيكس": "molecule_multipass.driver.Multipass.sanity_checks",
    "موليكول_مولتيباس_دريفير_مولتيباس_لوجين_خيارات": "molecule_multipass.driver.Multipass.login_options",
}

MOLECULE_MULTIPASS_CONSTS = {
}

IMPORT_MODULES = ['molecule_multipass', 'molecule_multipass.driver']
IMPORT_CHECK = r"(?<![\w.])(?:molecule_multipass)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOLECULE_MULTIPASS_HELP = [
    "# molecule_multipass - مكتبة molecule_multipass للغة APL",
]

_MOLECULE_MULTIPASS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _molecule_multipass_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOLECULE_MULTIPASS_CONSTS:
        return MOLECULE_MULTIPASS_CONSTS[word]
    if word in MOLECULE_MULTIPASS_FUNCS:
        return MOLECULE_MULTIPASS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOLECULE_MULTIPASS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOLECULE_MULTIPASS_TOKEN.sub(_molecule_multipass_replace, text)

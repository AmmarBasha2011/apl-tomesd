"""مولّد تلقائياً — مكتبة tomesd لـ APL.

مكتبة tomesd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tomesd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOMESD_FUNCS = {
    "توميسد_باتش_ابلي_باتش": "tomesd.patch.apply_patch",
    "توميسد_باتش_احذف_باتش": "tomesd.patch.remove_patch",
    "توميسد_باتش_كومبوت_ميرج": "tomesd.patch.compute_merge",
    "توميسد_باتش_ماك_توم_بلوك": "tomesd.patch.make_tome_block",
    "توميسد_باتش_ماك_ديفوسيرس_توم_بلوك": "tomesd.patch.make_diffusers_tome_block",
    "توميسد_باتش_هوك_توم_موديل": "tomesd.patch.hook_tome_model",
    "توميسد_ميرج_بيبارتيت_سوفت_ماتشينج_عشوائي_2_د": "tomesd.merge.bipartite_soft_matching_random2d",
    "توميسد_ميرج_دو_نوثينج": "tomesd.merge.do_nothing",
    "توميسد_ميرج_مبس_جاثير_وركاراوند": "tomesd.merge.mps_gather_workaround",
    "توميسد_وتيلس_يسينستانك_نص": "tomesd.utils.isinstance_str",
    "توميسد_وتيلس_ينيت_جينيراتور": "tomesd.utils.init_generator",
}

TOMESD_CONSTS = {
}

IMPORT_MODULES = ['tomesd', 'tomesd.merge', 'tomesd.patch', 'tomesd.utils']
IMPORT_CHECK = r"(?<![\w.])(?:tomesd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOMESD_HELP = [
    "# tomesd - مكتبة tomesd للغة APL",
]

_TOMESD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tomesd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOMESD_CONSTS:
        return TOMESD_CONSTS[word]
    if word in TOMESD_FUNCS:
        return TOMESD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOMESD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOMESD_TOKEN.sub(_tomesd_replace, text)

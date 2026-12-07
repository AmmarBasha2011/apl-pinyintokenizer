"""مولّد تلقائياً — مكتبة pinyintokenizer لـ APL.

مكتبة pinyintokenizer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pinyintokenizer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PINYINTOKENIZER_FUNCS = {
    "بينينتوكينيزير_بي_تري_نود": "pinyintokenizer.PyTrieNode",
    "بينينتوكينيزير_بي_تري_نود_أضف": "pinyintokenizer.PyTrieNode.add",
    "بينينتوكينيزير_بي_تري_نود_جد": "pinyintokenizer.PyTrieNode.find",
    "بينينتوكينيزير_بي_تري_نود_هل_سبيسيال_كاس": "pinyintokenizer.PyTrieNode.is_special_case",
    "بينينتوكينيزير_بينين_توكينيزير": "pinyintokenizer.PinyinTokenizer",
    "بينينتوكينيزير_بينين_توكينيزير_أضف": "pinyintokenizer.PinyinTokenizer.add",
    "بينينتوكينيزير_بينين_توكينيزير_توكينيز": "pinyintokenizer.PinyinTokenizer.tokenize",
    "بينينتوكينيزير_بينين_توكينيزير_سيتوب": "pinyintokenizer.PinyinTokenizer.setup",
}

PINYINTOKENIZER_CONSTS = {
}

IMPORT_MODULES = ['pinyintokenizer']
IMPORT_CHECK = r"(?<![\w.])(?:pinyintokenizer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PINYINTOKENIZER_HELP = [
    "# pinyintokenizer - مكتبة pinyintokenizer للغة APL",
]

_PINYINTOKENIZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pinyintokenizer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PINYINTOKENIZER_CONSTS:
        return PINYINTOKENIZER_CONSTS[word]
    if word in PINYINTOKENIZER_FUNCS:
        return PINYINTOKENIZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PINYINTOKENIZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PINYINTOKENIZER_TOKEN.sub(_pinyintokenizer_replace, text)

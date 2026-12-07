"""مولّد تلقائياً — مكتبة woocommerce لـ APL.

مكتبة woocommerce للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية woocommerce، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WOOCOMMERCE_FUNCS = {
    "وكوميرك_ابي_API": "woocommerce.api.API",
    "وكوميرك_ابي_API_احذف": "woocommerce.api.API.delete",
    "وكوميرك_ابي_API_بوت": "woocommerce.api.API.put",
    "وكوميرك_ابي_API_بوست": "woocommerce.api.API.post",
    "وكوميرك_ابي_API_جلب": "woocommerce.api.API.get",
    "وكوميرك_ابي_API_خيارات": "woocommerce.api.API.options",
    "وكوميرك_وث_O_اوث": "woocommerce.oauth.OAuth",
    "وكوميرك_وث_O_اوث_جلب_وث_ورل": "woocommerce.oauth.OAuth.get_oauth_url",
    "وكوميرك_وث_O_اوث_جينيرات_نونك": "woocommerce.oauth.OAuth.generate_nonce",
    "وكوميرك_وث_O_اوث_جينيرات_وث_سيجناتور": "woocommerce.oauth.OAuth.generate_oauth_signature",
    "وكوميرك_وث_O_اوث_مرتب_بارامس": "woocommerce.oauth.OAuth.sorted_params",
    "وكوميرك_وث_O_اوث_نورماليز_باراميتيرس": "woocommerce.oauth.OAuth.normalize_parameters",
}

WOOCOMMERCE_CONSTS = {
}

IMPORT_MODULES = ['woocommerce', 'woocommerce.api', 'woocommerce.oauth']
IMPORT_CHECK = r"(?<![\w.])(?:woocommerce)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WOOCOMMERCE_HELP = [
    "# woocommerce - مكتبة woocommerce للغة APL",
]

_WOOCOMMERCE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _woocommerce_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WOOCOMMERCE_CONSTS:
        return WOOCOMMERCE_CONSTS[word]
    if word in WOOCOMMERCE_FUNCS:
        return WOOCOMMERCE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WOOCOMMERCE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WOOCOMMERCE_TOKEN.sub(_woocommerce_replace, text)

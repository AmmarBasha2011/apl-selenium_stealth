"""مولّد تلقائياً — مكتبة selenium_stealth لـ APL.

مكتبة selenium_stealth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية selenium_stealth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SELENIUM_STEALTH_FUNCS = {
    "سيلينيوم_ستيلث_ستيلث": "selenium_stealth.stealth",
    "سيلينيوم_ستيلث_غلاف_يفالوات_عند_جديد_دوكومينت": "selenium_stealth.wrapper.evaluateOnNewDocument",
    "سيلينيوم_ستيلث_غلاف_يفالواتيون_نص": "selenium_stealth.wrapper.evaluationString",
    "سيلينيوم_ستيلث_وتيلس_ويث_وتيلس": "selenium_stealth.utils.with_utils",
    "سيلينيوم_ستيلث_ويبجل_فيندور_ويبجل_فيندور_وفيريد": "selenium_stealth.webgl_vendor.webgl_vendor_override",
}

SELENIUM_STEALTH_CONSTS = {
}

IMPORT_MODULES = ['selenium_stealth', 'selenium_stealth.chrome_app', 'selenium_stealth.chrome_runtime', 'selenium_stealth.hairline_fix', 'selenium_stealth.iframe_content_window', 'selenium_stealth.media_codecs', 'selenium_stealth.navigator_languages', 'selenium_stealth.navigator_permissions', 'selenium_stealth.navigator_plugins', 'selenium_stealth.navigator_vendor', 'selenium_stealth.navigator_webdriver', 'selenium_stealth.user_agent_override', 'selenium_stealth.utils', 'selenium_stealth.webgl_vendor', 'selenium_stealth.window_outerdimensions', 'selenium_stealth.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:selenium_stealth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SELENIUM_STEALTH_HELP = [
    "# selenium_stealth - مكتبة selenium_stealth للغة APL",
]

_SELENIUM_STEALTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _selenium_stealth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SELENIUM_STEALTH_CONSTS:
        return SELENIUM_STEALTH_CONSTS[word]
    if word in SELENIUM_STEALTH_FUNCS:
        return SELENIUM_STEALTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SELENIUM_STEALTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SELENIUM_STEALTH_TOKEN.sub(_selenium_stealth_replace, text)

"""مولّد تلقائياً — مكتبة faxbot لـ APL.

مكتبة faxbot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية faxbot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAXBOT_FUNCS = {
    "فاكسبوت_بلوجينس_بلوجين_ماناجير": "faxbot.plugins.PluginManager",
    "فاكسبوت_بلوجينس_بلوجين_ماناجير_جلب_بلوجين_إعداد": "faxbot.plugins.PluginManager.get_plugin_config",
    "فاكسبوت_بلوجينس_بلوجين_ماناجير_حدّث_بلوجين_إعداد": "faxbot.plugins.PluginManager.update_plugin_config",
    "فاكسبوت_بلوجينس_بلوجين_ماناجير_قائمة_بلوجينس": "faxbot.plugins.PluginManager.list_plugins",
    "فاكسبوت_بلوجينس_بلوجين_ماناجير_ينستال_بلوجين": "faxbot.plugins.PluginManager.install_plugin",
    "فاكسبوت_فاكسبوت_كلينت": "faxbot.FaxbotClient",
    "فاكسبوت_فاكسبوت_كلينت_تشيك_هيلث": "faxbot.FaxbotClient.check_health",
    "فاكسبوت_فاكسبوت_كلينت_جلب_ستاتوس": "faxbot.FaxbotClient.get_status",
    "فاكسبوت_فاكسبوت_كلينت_سيند_فاكس": "faxbot.FaxbotClient.send_fax",
}

FAXBOT_CONSTS = {
}

IMPORT_MODULES = ['faxbot', 'faxbot.plugins']
IMPORT_CHECK = r"(?<![\w.])(?:faxbot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAXBOT_HELP = [
    "# faxbot - مكتبة faxbot للغة APL",
]

_FAXBOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _faxbot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAXBOT_CONSTS:
        return FAXBOT_CONSTS[word]
    if word in FAXBOT_FUNCS:
        return FAXBOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAXBOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAXBOT_TOKEN.sub(_faxbot_replace, text)

"""مولّد تلقائياً — مكتبة claude_code_history لـ APL.

مكتبة claude_code_history للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية claude_code_history، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLAUDE_CODE_HISTORY_FUNCS = {
    "كلاود_كود_هيستوري_اب_بارس_ميساج_كونتينت": "claude_code_history.app.parse_message_content",
    "كلاود_كود_هيستوري_اب_جد_افيلابل_بورت": "claude_code_history.app.find_available_port",
    "كلاود_كود_هيستوري_اب_جلب_بروجيكتس": "claude_code_history.app.get_projects",
    "كلاود_كود_هيستوري_اب_جلب_كونفيرساتيون_ميساجيس": "claude_code_history.app.get_conversation_messages",
    "كلاود_كود_هيستوري_اب_جلب_كونفيرساتيونس": "claude_code_history.app.get_conversations",
    "كلاود_كود_هيستوري_اب_مين": "claude_code_history.app.main",
    "كلاود_كود_هيستوري_اب_هل_بورت_افيلابل": "claude_code_history.app.is_port_available",
    "كلاود_كود_هيستوري_اب_هيستوري_هاندلير": "claude_code_history.app.HistoryHandler",
    "كلاود_كود_هيستوري_اب_هيستوري_هاندلير_جلب_ستيليس": "claude_code_history.app.HistoryHandler.get_styles",
    "كلاود_كود_هيستوري_اب_هيستوري_هاندلير_دو_GET": "claude_code_history.app.HistoryHandler.do_GET",
    "كلاود_كود_هيستوري_اب_هيستوري_هاندلير_ريندير_بروجيكت": "claude_code_history.app.HistoryHandler.render_project",
    "كلاود_كود_هيستوري_اب_هيستوري_هاندلير_ريندير_كونفيرساتيون": "claude_code_history.app.HistoryHandler.render_conversation",
    "كلاود_كود_هيستوري_اب_هيستوري_هاندلير_ريندير_هوم": "claude_code_history.app.HistoryHandler.render_home",
    "كلاود_كود_هيستوري_اب_هيستوري_هاندلير_سيند_جسون": "claude_code_history.app.HistoryHandler.send_json",
    "كلاود_كود_هيستوري_اب_هيستوري_هاندلير_سيند_هتمل": "claude_code_history.app.HistoryHandler.send_html",
}

CLAUDE_CODE_HISTORY_CONSTS = {
}

IMPORT_MODULES = ['claude_code_history', 'claude_code_history.app']
IMPORT_CHECK = r"(?<![\w.])(?:claude_code_history)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLAUDE_CODE_HISTORY_HELP = [
    "# claude_code_history - مكتبة claude_code_history للغة APL",
]

_CLAUDE_CODE_HISTORY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _claude_code_history_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLAUDE_CODE_HISTORY_CONSTS:
        return CLAUDE_CODE_HISTORY_CONSTS[word]
    if word in CLAUDE_CODE_HISTORY_FUNCS:
        return CLAUDE_CODE_HISTORY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLAUDE_CODE_HISTORY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLAUDE_CODE_HISTORY_TOKEN.sub(_claude_code_history_replace, text)

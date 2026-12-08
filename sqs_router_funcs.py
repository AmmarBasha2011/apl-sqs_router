"""مولّد تلقائياً — مكتبة sqs_router لـ APL.

مكتبة sqs_router للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqs_router، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQS_ROUTER_FUNCS = {
    "سقس_راوتير_أنواع_ديسباتش_نتيجة": "sqs_router.types.DispatchResult",
    "سقس_راوتير_أنواع_ميساج_ميتاداتا": "sqs_router.types.MessageMetadata",
    "سقس_راوتير_راوتير_SQS_راوتير": "sqs_router.router.SQSRouter",
    "سقس_راوتير_راوتير_SQS_راوتير_افتراضي": "sqs_router.router.SQSRouter.default",
    "سقس_راوتير_راوتير_SQS_راوتير_ديسباتش": "sqs_router.router.SQSRouter.dispatch",
    "سقس_راوتير_راوتير_SQS_راوتير_عند": "sqs_router.router.SQSRouter.on",
    "سقس_راوتير_راوتير_SQS_راوتير_عند_خطأ": "sqs_router.router.SQSRouter.on_error",
    "سقس_راوتير_راوتير_SQS_راوتير_عند_كثير": "sqs_router.router.SQSRouter.on_many",
    "سقس_راوتير_يكسيبتيونس_SQS_راوتير_خطأ": "sqs_router.exceptions.SQSRouterError",
    "سقس_راوتير_يكسيبتيونس_ميسينج_نوع_فيلد_خطأ": "sqs_router.exceptions.MissingTypeFieldError",
    "سقس_راوتير_يكسيبتيونس_هاندلير_خطأ": "sqs_router.exceptions.HandlerError",
    "سقس_راوتير_يكسيبتيونس_ونكنون_ميساج_نوع_خطأ": "sqs_router.exceptions.UnknownMessageTypeError",
    "سقس_راوتير_يكسيبتيونس_ينفاليد_ميساج_بودي_خطأ": "sqs_router.exceptions.InvalidMessageBodyError",
}

SQS_ROUTER_CONSTS = {
}

IMPORT_MODULES = ['sqs_router', 'sqs_router.exceptions', 'sqs_router.router', 'sqs_router.types']
IMPORT_CHECK = r"(?<![\w.])(?:sqs_router)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQS_ROUTER_HELP = [
    "# sqs_router - مكتبة sqs_router للغة APL",
]

_SQS_ROUTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqs_router_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQS_ROUTER_CONSTS:
        return SQS_ROUTER_CONSTS[word]
    if word in SQS_ROUTER_FUNCS:
        return SQS_ROUTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQS_ROUTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQS_ROUTER_TOKEN.sub(_sqs_router_replace, text)

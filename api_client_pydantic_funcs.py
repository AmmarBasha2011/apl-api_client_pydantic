"""مولّد تلقائياً — مكتبة api_client_pydantic لـ APL.

مكتبة apiclient_pydantic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apiclient_pydantic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

API_CLIENT_PYDANTIC_FUNCS = {
    "ابيكلينت_بيدانتيك_سيرياليزيرس_سيرياليز": "apiclient_pydantic.serializers.serialize",
    "ابيكلينت_بيدانتيك_سيرياليزيرس_سيرياليز_كل_ميثودس": "apiclient_pydantic.serializers.serialize_all_methods",
    "ابيكلينت_بيدانتيك_سيرياليزيرس_فاليدات_استدعاء_غلاف": "apiclient_pydantic.serializers.ValidateCallWrapper",
    "ابيكلينت_بيدانتيك_ف_1_سيرياليزيرس_أساس_إعداد": "apiclient_pydantic.v1.serializers.BaseConfig",
    "ابيكلينت_بيدانتيك_ف_1_سيرياليزيرس_بارامس_سيرياليزير": "apiclient_pydantic.v1.serializers.ParamsSerializer",
    "ابيكلينت_بيدانتيك_ف_1_سيرياليزيرس_بارامس_سيرياليزير_ماك_نتيجة": "apiclient_pydantic.v1.serializers.ParamsSerializer.make_result",
    "ابيكلينت_بيدانتيك_ف_1_سيرياليزيرس_بارامس_سيرياليزير_ماك_وبجيكت_بارامس": "apiclient_pydantic.v1.serializers.ParamsSerializer.make_object_params",
    "ابيكلينت_بيدانتيك_ف_1_سيرياليزيرس_بارامس_وبجيكت": "apiclient_pydantic.v1.serializers.ParamsObject",
    "ابيكلينت_بيدانتيك_ف_1_سيرياليزيرس_جلب_تيبيد_انوتاتيون": "apiclient_pydantic.v1.serializers.get_typed_annotation",
    "ابيكلينت_بيدانتيك_ف_1_سيرياليزيرس_جلب_تيبيد_سيجناتور": "apiclient_pydantic.v1.serializers.get_typed_signature",
    "ابيكلينت_بيدانتيك_ف_1_سيرياليزيرس_ريسبونس_سيرياليزير": "apiclient_pydantic.v1.serializers.ResponseSerializer",
    "ابيكلينت_بيدانتيك_ف_1_سيرياليزيرس_سيرياليز": "apiclient_pydantic.v1.serializers.serialize",
    "ابيكلينت_بيدانتيك_ف_1_سيرياليزيرس_سيرياليز_كل_ميثودس": "apiclient_pydantic.v1.serializers.serialize_all_methods",
    "ابيكلينت_بيدانتيك_ف_1_سيرياليزيرس_ماك_فورواردريف": "apiclient_pydantic.v1.serializers.make_forwardref",
    "ابيكلينت_بيدانتيك_ف_1_وتيلس_هل_بيدانتيك_موديل": "apiclient_pydantic.v1.utils.is_pydantic_model",
}

API_CLIENT_PYDANTIC_CONSTS = {
    "ابيكلينت_بيدانتيك_سيرياليزيرس_TYPE_تشيكينج": "apiclient_pydantic.serializers.TYPE_CHECKING",
}

IMPORT_MODULES = ['apiclient_pydantic', 'apiclient_pydantic.serializers', 'apiclient_pydantic.v1.serializers', 'apiclient_pydantic.v1.utils']
IMPORT_CHECK = r"(?<![\w.])(?:apiclient_pydantic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

API_CLIENT_PYDANTIC_HELP = [
    "# api_client_pydantic - مكتبة apiclient_pydantic للغة APL",
]

_API_CLIENT_PYDANTIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _api_client_pydantic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in API_CLIENT_PYDANTIC_CONSTS:
        return API_CLIENT_PYDANTIC_CONSTS[word]
    if word in API_CLIENT_PYDANTIC_FUNCS:
        return API_CLIENT_PYDANTIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def API_CLIENT_PYDANTIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _API_CLIENT_PYDANTIC_TOKEN.sub(_api_client_pydantic_replace, text)

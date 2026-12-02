"""مولّد تلقائياً — مكتبة respx لـ APL.

محاكاة httpx.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية respx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RESPX_FUNCS = {
    "ريسبكس_ابي_أضف": "respx.api.add",
    "ريسبكس_ابي_إيقاف": "respx.api.stop",
    "ريسبكس_ابي_احذف": "respx.api.delete",
    "ريسبكس_ابي_اسحب": "respx.api.pop",
    "ريسبكس_ابي_امسح": "respx.api.clear",
    "ريسبكس_ابي_باتش": "respx.api.patch",
    "ريسبكس_ابي_بدء": "respx.api.start",
    "ريسبكس_ابي_بوت": "respx.api.put",
    "ريسبكس_ابي_بوست": "respx.api.post",
    "ريسبكس_ابي_جلب": "respx.api.get",
    "ريسبكس_ابي_خيارات": "respx.api.options",
    "ريسبكس_ابي_رأس": "respx.api.head",
    "ريسبكس_ابي_راوت": "respx.api.route",
    "ريسبكس_ابي_ريسيت": "respx.api.reset",
    "ريسبكس_ابي_ريكويست": "respx.api.request",
    "ريسبكس_باتيرنس_JSON": "respx.patterns.JSON",
    "ريسبكس_باتيرنس_JSON_بارس": "respx.patterns.JSON.parse",
    "ريسبكس_باتيرنس_JSON_كلين": "respx.patterns.JSON.clean",
    "ريسبكس_باتيرنس_JSON_هاش": "respx.patterns.JSON.hash",
    "ريسبكس_باتيرنس_M": "respx.patterns.M",
    "ريسبكس_باتيرنس_URL": "respx.patterns.URL",
    "ريسبكس_باتيرنس_URL_بارس": "respx.patterns.URL.parse",
    "ريسبكس_باتيرنس_URL_كلين": "respx.patterns.URL.clean",
    "ريسبكس_باتيرنس_باتيرن": "respx.patterns.Pattern",
    "ريسبكس_باتيرنس_باتيرن_بارس": "respx.patterns.Pattern.parse",
    "ريسبكس_باتيرنس_باتيرن_ستريب_أساس": "respx.patterns.Pattern.strip_base",
    "ريسبكس_باتيرنس_باتيرن_طابق": "respx.patterns.Pattern.match",
    "ريسبكس_باتيرنس_باتيرن_كلين": "respx.patterns.Pattern.clean",
    "ريسبكس_باتيرنس_بارامس": "respx.patterns.Params",
    "ريسبكس_باتيرنس_بارامس_بارس": "respx.patterns.Params.parse",
    "ريسبكس_باتيرنس_بارامس_كلين": "respx.patterns.Params.clean",
    "ريسبكس_باتيرنس_بارس_ورل": "respx.patterns.parse_url",
    "ريسبكس_باتيرنس_بارس_ورل_باتيرنس": "respx.patterns.parse_url_patterns",
    "ريسبكس_باتيرنس_بورت": "respx.patterns.Port",
    "ريسبكس_باتيرنس_بورت_بارس": "respx.patterns.Port.parse",
    "ريسبكس_باتيرنس_بيانات": "respx.patterns.Data",
    "ريسبكس_باتيرنس_بيانات_بارس": "respx.patterns.Data.parse",
    "ريسبكس_باتيرنس_بيانات_كلين": "respx.patterns.Data.clean",
    "ريسبكس_باتيرنس_جلب_ستشيم_بورت": "respx.patterns.get_scheme_port",
    "ريسبكس_باتيرنس_ستشيم": "respx.patterns.Scheme",
    "ريسبكس_باتيرنس_ستشيم_بارس": "respx.patterns.Scheme.parse",
    "ريسبكس_باتيرنس_ستشيم_كلين": "respx.patterns.Scheme.clean",
    "ريسبكس_باتيرنس_طابق": "respx.patterns.Match",
    "ريسبكس_باتيرنس_فيليس": "respx.patterns.Files",
    "ريسبكس_باتيرنس_فيليس_بارس": "respx.patterns.Files.parse",
    "ريسبكس_باتيرنس_فيليس_كلين": "respx.patterns.Files.clean",
    "ريسبكس_باتيرنس_كوكيس": "respx.patterns.Cookies",
    "ريسبكس_باتيرنس_كوكيس_بارس": "respx.patterns.Cookies.parse",
    "ريسبكس_باتيرنس_كوكيس_كلين": "respx.patterns.Cookies.clean",
    "ريسبكس_باتيرنس_كومبين": "respx.patterns.combine",
    "ريسبكس_باتيرنس_كونتينت": "respx.patterns.Content",
    "ريسبكس_باتيرنس_كونتينت_كلين": "respx.patterns.Content.clean",
    "ريسبكس_باتيرنس_كونتينت_ميكسين": "respx.patterns.ContentMixin",
    "ريسبكس_باتيرنس_كونتينت_ميكسين_بارس": "respx.patterns.ContentMixin.parse",
    "ريسبكس_باتيرنس_لوكوب": "respx.patterns.Lookup",
    "ريسبكس_باتيرنس_مسار": "respx.patterns.Path",
    "ريسبكس_باتيرنس_مسار_باتيرن": "respx.patterns.PathPattern",
    "ريسبكس_باتيرنس_مسار_بارس": "respx.patterns.Path.parse",
    "ريسبكس_باتيرنس_مسار_ستريب_أساس": "respx.patterns.Path.strip_base",
    "ريسبكس_باتيرنس_مسار_كلين": "respx.patterns.Path.clean",
    "ريسبكس_باتيرنس_مولتي_عناصر_ميكسين": "respx.patterns.MultiItemsMixin",
    "ريسبكس_باتيرنس_ميثود": "respx.patterns.Method",
    "ريسبكس_باتيرنس_ميثود_بارس": "respx.patterns.Method.parse",
    "ريسبكس_باتيرنس_ميثود_كلين": "respx.patterns.Method.clean",
    "ريسبكس_باتيرنس_ميرج_باتيرنس": "respx.patterns.merge_patterns",
    "ريسبكس_باتيرنس_نوب": "respx.patterns.Noop",
    "ريسبكس_باتيرنس_نوب_طابق": "respx.patterns.Noop.match",
    "ريسبكس_باتيرنس_هوست": "respx.patterns.Host",
    "ريسبكس_باتيرنس_هوست_بارس": "respx.patterns.Host.parse",
    "ريسبكس_باتيرنس_هوست_كلين": "respx.patterns.Host.clean",
    "ريسبكس_باتيرنس_هيديرس": "respx.patterns.Headers",
    "ريسبكس_باتيرنس_هيديرس_بارس": "respx.patterns.Headers.parse",
    "ريسبكس_باتيرنس_هيديرس_كلين": "respx.patterns.Headers.clean",
    "ريسبكس_ترانسبورتس_تري_ترانسبورت": "respx.transports.TryTransport",
    "ريسبكس_ترانسبورتس_تري_ترانسبورت_هاندل_اسينك_ريكويست": "respx.transports.TryTransport.handle_async_request",
    "ريسبكس_ترانسبورتس_تري_ترانسبورت_هاندل_ريكويست": "respx.transports.TryTransport.handle_request",
    "ريسبكس_ترانسبورتس_موك_ترانسبورت": "respx.transports.MockTransport",
    "ريسبكس_راوتير_راوتير": "respx.router.Router",
    "ريسبكس_راوتير_راوتير_أضف": "respx.router.Router.add",
    "ريسبكس_راوتير_راوتير_احذف": "respx.router.Router.delete",
    "ريسبكس_راوتير_راوتير_اريسولف": "respx.router.Router.aresolve",
    "ريسبكس_راوتير_راوتير_اسحب": "respx.router.Router.pop",
    "ريسبكس_راوتير_راوتير_اسيرت_كل_كاليد": "respx.router.Router.assert_all_called",
    "ريسبكس_راوتير_راوتير_اسينك_هاندلير": "respx.router.Router.async_handler",
    "ريسبكس_راوتير_راوتير_امسح": "respx.router.Router.clear",
    "ريسبكس_راوتير_راوتير_باتش": "respx.router.Router.patch",
    "ريسبكس_راوتير_راوتير_بوت": "respx.router.Router.put",
    "ريسبكس_راوتير_راوتير_بوست": "respx.router.Router.post",
    "ريسبكس_راوتير_راوتير_جلب": "respx.router.Router.get",
    "ريسبكس_راوتير_راوتير_خيارات": "respx.router.Router.options",
    "ريسبكس_راوتير_راوتير_رأس": "respx.router.Router.head",
    "ريسبكس_راوتير_راوتير_راوت": "respx.router.Router.route",
    "ريسبكس_راوتير_راوتير_رولباك": "respx.router.Router.rollback",
    "ريسبكس_راوتير_راوتير_ريسولف": "respx.router.Router.resolve",
    "ريسبكس_راوتير_راوتير_ريسولفير": "respx.router.Router.resolver",
    "ريسبكس_راوتير_راوتير_ريسيت": "respx.router.Router.reset",
    "ريسبكس_راوتير_راوتير_ريكورد": "respx.router.Router.record",
    "ريسبكس_راوتير_راوتير_ريكويست": "respx.router.Router.request",
    "ريسبكس_راوتير_راوتير_سنابشوت": "respx.router.Router.snapshot",
    "ريسبكس_راوتير_راوتير_هاندلير": "respx.router.Router.handler",
    "ريسبكس_راوتير_موك_راوتير": "respx.router.MockRouter",
    "ريسبكس_راوتير_موك_راوتير_إيقاف": "respx.router.MockRouter.stop",
    "ريسبكس_راوتير_موك_راوتير_بدء": "respx.router.MockRouter.start",
    "ريسبكس_موديلس_استدعاء": "respx.models.Call",
    "ريسبكس_موديلس_استدعاء_قائمة": "respx.models.CallList",
    "ريسبكس_موديلس_استدعاء_قائمة_ريكورد": "respx.models.CallList.record",
    "ريسبكس_موديلس_باس_ثراوغ": "respx.models.PassThrough",
    "ريسبكس_موديلس_راوت": "respx.models.Route",
    "ريسبكس_موديلس_راوت_باس_ثراوغ": "respx.models.Route.pass_through",
    "ريسبكس_موديلس_راوت_رولباك": "respx.models.Route.rollback",
    "ريسبكس_موديلس_راوت_ريسبوند": "respx.models.Route.respond",
    "ريسبكس_موديلس_راوت_ريسولف": "respx.models.Route.resolve",
    "ريسبكس_موديلس_راوت_ريسيت": "respx.models.Route.reset",
    "ريسبكس_موديلس_راوت_سنابشوت": "respx.models.Route.snapshot",
    "ريسبكس_موديلس_راوت_طابق": "respx.models.Route.match",
    "ريسبكس_موديلس_راوت_قائمة": "respx.models.RouteList",
    "ريسبكس_موديلس_راوت_قائمة_أضف": "respx.models.RouteList.add",
    "ريسبكس_موديلس_راوت_قائمة_اسحب": "respx.models.RouteList.pop",
    "ريسبكس_موديلس_راوت_قائمة_امسح": "respx.models.RouteList.clear",
    "ريسبكس_موديلس_راوت_موك": "respx.models.Route.mock",
    "ريسبكس_موديلس_ريسولفيد_راوت": "respx.models.ResolvedRoute",
    "ريسبكس_موديلس_سيد_يفيكت_خطأ": "respx.models.SideEffectError",
    "ريسبكس_موديلس_كل_موكيد_اسيرتيون_خطأ": "respx.models.AllMockedAssertionError",
    "ريسبكس_موديلس_كلون_ريسبونس": "respx.models.clone_response",
    "ريسبكس_موديلس_موك_ريسبونس": "respx.models.MockResponse",
    "ريسبكس_موكس_HTTPX_موكير": "respx.mocks.HTTPXMocker",
    "ريسبكس_موكس_HTTPX_موكير_موك": "respx.mocks.HTTPXMocker.mock",
    "ريسبكس_موكس_HTTP_كور_موكير": "respx.mocks.HTTPCoreMocker",
    "ريسبكس_موكس_HTTP_كور_موكير_إلى_هتبكس_ريكويست": "respx.mocks.HTTPCoreMocker.to_httpx_request",
    "ريسبكس_موكس_HTTP_كور_موكير_بريبار_اسينك_ريكويست": "respx.mocks.HTTPCoreMocker.prepare_async_request",
    "ريسبكس_موكس_HTTP_كور_موكير_بريبار_تزامن_ريكويست": "respx.mocks.HTTPCoreMocker.prepare_sync_request",
    "ريسبكس_موكس_HTTP_كور_موكير_فروم_اسينك_هتبكس_ريسبونس": "respx.mocks.HTTPCoreMocker.from_async_httpx_response",
    "ريسبكس_موكس_HTTP_كور_موكير_فروم_تزامن_هتبكس_ريسبونس": "respx.mocks.HTTPCoreMocker.from_sync_httpx_response",
    "ريسبكس_موكس_مجرد_ريكويست_موكير": "respx.mocks.AbstractRequestMocker",
    "ريسبكس_موكس_مجرد_ريكويست_موكير_إلى_هتبكس_ريكويست": "respx.mocks.AbstractRequestMocker.to_httpx_request",
    "ريسبكس_موكس_مجرد_ريكويست_موكير_بريبار_اسينك_ريكويست": "respx.mocks.AbstractRequestMocker.prepare_async_request",
    "ريسبكس_موكس_مجرد_ريكويست_موكير_بريبار_تزامن_ريكويست": "respx.mocks.AbstractRequestMocker.prepare_sync_request",
    "ريسبكس_موكس_مجرد_ريكويست_موكير_فروم_اسينك_هتبكس_ريسبونس": "respx.mocks.AbstractRequestMocker.from_async_httpx_response",
    "ريسبكس_موكس_مجرد_ريكويست_موكير_فروم_تزامن_هتبكس_ريسبونس": "respx.mocks.AbstractRequestMocker.from_sync_httpx_response",
    "ريسبكس_موكس_مجرد_ريكويست_موكير_موك": "respx.mocks.AbstractRequestMocker.mock",
    "ريسبكس_موكس_موكير": "respx.mocks.Mocker",
    "ريسبكس_موكس_موكير_أضف_تارجيتس": "respx.mocks.Mocker.add_targets",
    "ريسبكس_موكس_موكير_إيقاف": "respx.mocks.Mocker.stop",
    "ريسبكس_موكس_موكير_احذف_تارجيتس": "respx.mocks.Mocker.remove_targets",
    "ريسبكس_موكس_موكير_اسينك_هاندلير": "respx.mocks.Mocker.async_handler",
    "ريسبكس_موكس_موكير_بدء": "respx.mocks.Mocker.start",
    "ريسبكس_موكس_موكير_ريجيستير": "respx.mocks.Mocker.register",
    "ريسبكس_موكس_موكير_ريستارت": "respx.mocks.Mocker.restart",
    "ريسبكس_موكس_موكير_موك": "respx.mocks.Mocker.mock",
    "ريسبكس_موكس_موكير_هاندلير": "respx.mocks.Mocker.handler",
    "ريسبكس_موكس_موكير_ونريجيستير": "respx.mocks.Mocker.unregister",
    "ريسبكس_هاندليرس_ASGI_هاندلير": "respx.handlers.ASGIHandler",
    "ريسبكس_هاندليرس_WSGI_هاندلير": "respx.handlers.WSGIHandler",
    "ريسبكس_هاندليرس_اسينك_ترانسبورت_هاندلير": "respx.handlers.AsyncTransportHandler",
    "ريسبكس_هاندليرس_ترانسبورت_هاندلير": "respx.handlers.TransportHandler",
    "ريسبكس_وتيلس_ديكود_بيانات": "respx.utils.decode_data",
    "ريسبكس_وتيلس_ضبط_كوكي": "respx.utils.SetCookie",
    "ريسبكس_وتيلس_مولتي_عناصر": "respx.utils.MultiItems",
    "ريسبكس_وتيلس_مولتي_عناصر_ألحق": "respx.utils.MultiItems.append",
    "ريسبكس_وتيلس_مولتي_عناصر_جلب_قائمة": "respx.utils.MultiItems.get_list",
    "ريسبكس_وتيلس_مولتي_عناصر_مولتي_عناصر": "respx.utils.MultiItems.multi_items",
}

RESPX_CONSTS = {
    "ريسبكس_ترانسبورتس_TYPE_تشيكينج": "respx.transports.TYPE_CHECKING",
    "ريسبكس_موكس_TYPE_تشيكينج": "respx.mocks.TYPE_CHECKING",
    "ريسبكس_موكس_افتراضي_موكير": "respx.mocks.DEFAULT_MOCKER",
}

IMPORT_MODULES = ['respx', 'respx.api', 'respx.handlers', 'respx.mocks', 'respx.models', 'respx.patterns', 'respx.router', 'respx.transports', 'respx.utils']
IMPORT_CHECK = r"(?<![\w.])(?:respx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RESPX_HELP = [
    "# respx - محاكاة httpx",
]

_RESPX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _respx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RESPX_CONSTS:
        return RESPX_CONSTS[word]
    if word in RESPX_FUNCS:
        return RESPX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RESPX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RESPX_TOKEN.sub(_respx_replace, text)

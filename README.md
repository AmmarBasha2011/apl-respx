Last updated: 2026-12-02

# مكتبة respx للغة APL

محاكاة httpx. كلمات عربية للغة APL تلف حزمة Python الحقيقية `respx`.

## التثبيت

```
عمار مكتبة تحميل respx
```

أو من داخل مشروعك:

```apl
استورد respx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `respx`، فلازم تكون متسطبة:

```
pip install respx
```

## الكلمات اللي بتضيفها

**164 عنصراً عربياً** (الدوال: 161، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريسبكس_ابي_أضف` | `respx.api.add` | دالة |
| `ريسبكس_ابي_إيقاف` | `respx.api.stop` | دالة |
| `ريسبكس_ابي_احذف` | `respx.api.delete` | دالة |
| `ريسبكس_ابي_اسحب` | `respx.api.pop` | دالة |
| `ريسبكس_ابي_امسح` | `respx.api.clear` | دالة |
| `ريسبكس_ابي_باتش` | `respx.api.patch` | دالة |
| `ريسبكس_ابي_بدء` | `respx.api.start` | دالة |
| `ريسبكس_ابي_بوت` | `respx.api.put` | دالة |
| `ريسبكس_ابي_بوست` | `respx.api.post` | دالة |
| `ريسبكس_ابي_جلب` | `respx.api.get` | دالة |
| `ريسبكس_ابي_خيارات` | `respx.api.options` | دالة |
| `ريسبكس_ابي_رأس` | `respx.api.head` | دالة |
| `ريسبكس_ابي_راوت` | `respx.api.route` | دالة |
| `ريسبكس_ابي_ريسيت` | `respx.api.reset` | دالة |
| `ريسبكس_ابي_ريكويست` | `respx.api.request` | دالة |
| `ريسبكس_باتيرنس_JSON` | `respx.patterns.JSON` | دالة |
| `ريسبكس_باتيرنس_JSON_بارس` | `respx.patterns.JSON.parse` | دالة |
| `ريسبكس_باتيرنس_JSON_كلين` | `respx.patterns.JSON.clean` | دالة |
| `ريسبكس_باتيرنس_JSON_هاش` | `respx.patterns.JSON.hash` | دالة |
| `ريسبكس_باتيرنس_M` | `respx.patterns.M` | دالة |
| `ريسبكس_باتيرنس_URL` | `respx.patterns.URL` | دالة |
| `ريسبكس_باتيرنس_URL_بارس` | `respx.patterns.URL.parse` | دالة |
| `ريسبكس_باتيرنس_URL_كلين` | `respx.patterns.URL.clean` | دالة |
| `ريسبكس_باتيرنس_باتيرن` | `respx.patterns.Pattern` | دالة |
| `ريسبكس_باتيرنس_باتيرن_بارس` | `respx.patterns.Pattern.parse` | دالة |
| `ريسبكس_باتيرنس_باتيرن_ستريب_أساس` | `respx.patterns.Pattern.strip_base` | دالة |
| `ريسبكس_باتيرنس_باتيرن_طابق` | `respx.patterns.Pattern.match` | دالة |
| `ريسبكس_باتيرنس_باتيرن_كلين` | `respx.patterns.Pattern.clean` | دالة |
| `ريسبكس_باتيرنس_بارامس` | `respx.patterns.Params` | دالة |
| `ريسبكس_باتيرنس_بارامس_بارس` | `respx.patterns.Params.parse` | دالة |
| `ريسبكس_باتيرنس_بارامس_كلين` | `respx.patterns.Params.clean` | دالة |
| `ريسبكس_باتيرنس_بارس_ورل` | `respx.patterns.parse_url` | دالة |
| `ريسبكس_باتيرنس_بارس_ورل_باتيرنس` | `respx.patterns.parse_url_patterns` | دالة |
| `ريسبكس_باتيرنس_بورت` | `respx.patterns.Port` | دالة |
| `ريسبكس_باتيرنس_بورت_بارس` | `respx.patterns.Port.parse` | دالة |
| `ريسبكس_باتيرنس_بيانات` | `respx.patterns.Data` | دالة |
| `ريسبكس_باتيرنس_بيانات_بارس` | `respx.patterns.Data.parse` | دالة |
| `ريسبكس_باتيرنس_بيانات_كلين` | `respx.patterns.Data.clean` | دالة |
| `ريسبكس_باتيرنس_جلب_ستشيم_بورت` | `respx.patterns.get_scheme_port` | دالة |
| `ريسبكس_باتيرنس_ستشيم` | `respx.patterns.Scheme` | دالة |
| `ريسبكس_باتيرنس_ستشيم_بارس` | `respx.patterns.Scheme.parse` | دالة |
| `ريسبكس_باتيرنس_ستشيم_كلين` | `respx.patterns.Scheme.clean` | دالة |
| `ريسبكس_باتيرنس_طابق` | `respx.patterns.Match` | دالة |
| `ريسبكس_باتيرنس_فيليس` | `respx.patterns.Files` | دالة |
| `ريسبكس_باتيرنس_فيليس_بارس` | `respx.patterns.Files.parse` | دالة |
| `ريسبكس_باتيرنس_فيليس_كلين` | `respx.patterns.Files.clean` | دالة |
| `ريسبكس_باتيرنس_كوكيس` | `respx.patterns.Cookies` | دالة |
| `ريسبكس_باتيرنس_كوكيس_بارس` | `respx.patterns.Cookies.parse` | دالة |
| `ريسبكس_باتيرنس_كوكيس_كلين` | `respx.patterns.Cookies.clean` | دالة |
| `ريسبكس_باتيرنس_كومبين` | `respx.patterns.combine` | دالة |
| `ريسبكس_باتيرنس_كونتينت` | `respx.patterns.Content` | دالة |
| `ريسبكس_باتيرنس_كونتينت_كلين` | `respx.patterns.Content.clean` | دالة |
| `ريسبكس_باتيرنس_كونتينت_ميكسين` | `respx.patterns.ContentMixin` | دالة |
| `ريسبكس_باتيرنس_كونتينت_ميكسين_بارس` | `respx.patterns.ContentMixin.parse` | دالة |
| `ريسبكس_باتيرنس_لوكوب` | `respx.patterns.Lookup` | دالة |
| `ريسبكس_باتيرنس_مسار` | `respx.patterns.Path` | دالة |
| `ريسبكس_باتيرنس_مسار_باتيرن` | `respx.patterns.PathPattern` | دالة |
| `ريسبكس_باتيرنس_مسار_بارس` | `respx.patterns.Path.parse` | دالة |
| `ريسبكس_باتيرنس_مسار_ستريب_أساس` | `respx.patterns.Path.strip_base` | دالة |
| `ريسبكس_باتيرنس_مسار_كلين` | `respx.patterns.Path.clean` | دالة |
| `ريسبكس_باتيرنس_مولتي_عناصر_ميكسين` | `respx.patterns.MultiItemsMixin` | دالة |
| `ريسبكس_باتيرنس_ميثود` | `respx.patterns.Method` | دالة |
| `ريسبكس_باتيرنس_ميثود_بارس` | `respx.patterns.Method.parse` | دالة |
| `ريسبكس_باتيرنس_ميثود_كلين` | `respx.patterns.Method.clean` | دالة |
| `ريسبكس_باتيرنس_ميرج_باتيرنس` | `respx.patterns.merge_patterns` | دالة |
| `ريسبكس_باتيرنس_نوب` | `respx.patterns.Noop` | دالة |
| `ريسبكس_باتيرنس_نوب_طابق` | `respx.patterns.Noop.match` | دالة |
| `ريسبكس_باتيرنس_هوست` | `respx.patterns.Host` | دالة |
| `ريسبكس_باتيرنس_هوست_بارس` | `respx.patterns.Host.parse` | دالة |
| `ريسبكس_باتيرنس_هوست_كلين` | `respx.patterns.Host.clean` | دالة |
| `ريسبكس_باتيرنس_هيديرس` | `respx.patterns.Headers` | دالة |
| `ريسبكس_باتيرنس_هيديرس_بارس` | `respx.patterns.Headers.parse` | دالة |
| `ريسبكس_باتيرنس_هيديرس_كلين` | `respx.patterns.Headers.clean` | دالة |
| `ريسبكس_ترانسبورتس_تري_ترانسبورت` | `respx.transports.TryTransport` | دالة |
| `ريسبكس_ترانسبورتس_تري_ترانسبورت_هاندل_اسينك_ريكويست` | `respx.transports.TryTransport.handle_async_request` | دالة |
| `ريسبكس_ترانسبورتس_تري_ترانسبورت_هاندل_ريكويست` | `respx.transports.TryTransport.handle_request` | دالة |
| `ريسبكس_ترانسبورتس_موك_ترانسبورت` | `respx.transports.MockTransport` | دالة |
| `ريسبكس_راوتير_راوتير` | `respx.router.Router` | دالة |
| `ريسبكس_راوتير_راوتير_أضف` | `respx.router.Router.add` | دالة |
| `ريسبكس_راوتير_راوتير_احذف` | `respx.router.Router.delete` | دالة |
| `ريسبكس_راوتير_راوتير_اريسولف` | `respx.router.Router.aresolve` | دالة |
| `ريسبكس_راوتير_راوتير_اسحب` | `respx.router.Router.pop` | دالة |
| `ريسبكس_راوتير_راوتير_اسيرت_كل_كاليد` | `respx.router.Router.assert_all_called` | دالة |
| `ريسبكس_راوتير_راوتير_اسينك_هاندلير` | `respx.router.Router.async_handler` | دالة |
| `ريسبكس_راوتير_راوتير_امسح` | `respx.router.Router.clear` | دالة |
| `ريسبكس_راوتير_راوتير_باتش` | `respx.router.Router.patch` | دالة |
| `ريسبكس_راوتير_راوتير_بوت` | `respx.router.Router.put` | دالة |
| `ريسبكس_راوتير_راوتير_بوست` | `respx.router.Router.post` | دالة |
| `ريسبكس_راوتير_راوتير_جلب` | `respx.router.Router.get` | دالة |
| `ريسبكس_راوتير_راوتير_خيارات` | `respx.router.Router.options` | دالة |
| `ريسبكس_راوتير_راوتير_رأس` | `respx.router.Router.head` | دالة |
| `ريسبكس_راوتير_راوتير_راوت` | `respx.router.Router.route` | دالة |
| `ريسبكس_راوتير_راوتير_رولباك` | `respx.router.Router.rollback` | دالة |
| `ريسبكس_راوتير_راوتير_ريسولف` | `respx.router.Router.resolve` | دالة |
| `ريسبكس_راوتير_راوتير_ريسولفير` | `respx.router.Router.resolver` | دالة |
| `ريسبكس_راوتير_راوتير_ريسيت` | `respx.router.Router.reset` | دالة |
| `ريسبكس_راوتير_راوتير_ريكورد` | `respx.router.Router.record` | دالة |
| `ريسبكس_راوتير_راوتير_ريكويست` | `respx.router.Router.request` | دالة |
| `ريسبكس_راوتير_راوتير_سنابشوت` | `respx.router.Router.snapshot` | دالة |
| `ريسبكس_راوتير_راوتير_هاندلير` | `respx.router.Router.handler` | دالة |
| `ريسبكس_راوتير_موك_راوتير` | `respx.router.MockRouter` | دالة |
| `ريسبكس_راوتير_موك_راوتير_إيقاف` | `respx.router.MockRouter.stop` | دالة |
| `ريسبكس_راوتير_موك_راوتير_بدء` | `respx.router.MockRouter.start` | دالة |
| `ريسبكس_موديلس_استدعاء` | `respx.models.Call` | دالة |
| `ريسبكس_موديلس_استدعاء_قائمة` | `respx.models.CallList` | دالة |
| `ريسبكس_موديلس_استدعاء_قائمة_ريكورد` | `respx.models.CallList.record` | دالة |
| `ريسبكس_موديلس_باس_ثراوغ` | `respx.models.PassThrough` | دالة |
| `ريسبكس_موديلس_راوت` | `respx.models.Route` | دالة |
| `ريسبكس_موديلس_راوت_باس_ثراوغ` | `respx.models.Route.pass_through` | دالة |
| `ريسبكس_موديلس_راوت_رولباك` | `respx.models.Route.rollback` | دالة |
| `ريسبكس_موديلس_راوت_ريسبوند` | `respx.models.Route.respond` | دالة |
| `ريسبكس_موديلس_راوت_ريسولف` | `respx.models.Route.resolve` | دالة |
| `ريسبكس_موديلس_راوت_ريسيت` | `respx.models.Route.reset` | دالة |
| `ريسبكس_موديلس_راوت_سنابشوت` | `respx.models.Route.snapshot` | دالة |
| `ريسبكس_موديلس_راوت_طابق` | `respx.models.Route.match` | دالة |
| `ريسبكس_موديلس_راوت_قائمة` | `respx.models.RouteList` | دالة |
| `ريسبكس_موديلس_راوت_قائمة_أضف` | `respx.models.RouteList.add` | دالة |
| `ريسبكس_موديلس_راوت_قائمة_اسحب` | `respx.models.RouteList.pop` | دالة |
| `ريسبكس_موديلس_راوت_قائمة_امسح` | `respx.models.RouteList.clear` | دالة |
| `ريسبكس_موديلس_راوت_موك` | `respx.models.Route.mock` | دالة |
| `ريسبكس_موديلس_ريسولفيد_راوت` | `respx.models.ResolvedRoute` | دالة |
| `ريسبكس_موديلس_سيد_يفيكت_خطأ` | `respx.models.SideEffectError` | دالة |
| `ريسبكس_موديلس_كل_موكيد_اسيرتيون_خطأ` | `respx.models.AllMockedAssertionError` | دالة |
| `ريسبكس_موديلس_كلون_ريسبونس` | `respx.models.clone_response` | دالة |
| `ريسبكس_موديلس_موك_ريسبونس` | `respx.models.MockResponse` | دالة |
| `ريسبكس_موكس_HTTPX_موكير` | `respx.mocks.HTTPXMocker` | دالة |
| `ريسبكس_موكس_HTTPX_موكير_موك` | `respx.mocks.HTTPXMocker.mock` | دالة |
| `ريسبكس_موكس_HTTP_كور_موكير` | `respx.mocks.HTTPCoreMocker` | دالة |
| `ريسبكس_موكس_HTTP_كور_موكير_إلى_هتبكس_ريكويست` | `respx.mocks.HTTPCoreMocker.to_httpx_request` | دالة |
| `ريسبكس_موكس_HTTP_كور_موكير_بريبار_اسينك_ريكويست` | `respx.mocks.HTTPCoreMocker.prepare_async_request` | دالة |
| `ريسبكس_موكس_HTTP_كور_موكير_بريبار_تزامن_ريكويست` | `respx.mocks.HTTPCoreMocker.prepare_sync_request` | دالة |
| `ريسبكس_موكس_HTTP_كور_موكير_فروم_اسينك_هتبكس_ريسبونس` | `respx.mocks.HTTPCoreMocker.from_async_httpx_response` | دالة |
| `ريسبكس_موكس_HTTP_كور_موكير_فروم_تزامن_هتبكس_ريسبونس` | `respx.mocks.HTTPCoreMocker.from_sync_httpx_response` | دالة |
| `ريسبكس_موكس_مجرد_ريكويست_موكير` | `respx.mocks.AbstractRequestMocker` | دالة |
| `ريسبكس_موكس_مجرد_ريكويست_موكير_إلى_هتبكس_ريكويست` | `respx.mocks.AbstractRequestMocker.to_httpx_request` | دالة |
| `ريسبكس_موكس_مجرد_ريكويست_موكير_بريبار_اسينك_ريكويست` | `respx.mocks.AbstractRequestMocker.prepare_async_request` | دالة |
| `ريسبكس_موكس_مجرد_ريكويست_موكير_بريبار_تزامن_ريكويست` | `respx.mocks.AbstractRequestMocker.prepare_sync_request` | دالة |
| `ريسبكس_موكس_مجرد_ريكويست_موكير_فروم_اسينك_هتبكس_ريسبونس` | `respx.mocks.AbstractRequestMocker.from_async_httpx_response` | دالة |
| `ريسبكس_موكس_مجرد_ريكويست_موكير_فروم_تزامن_هتبكس_ريسبونس` | `respx.mocks.AbstractRequestMocker.from_sync_httpx_response` | دالة |
| `ريسبكس_موكس_مجرد_ريكويست_موكير_موك` | `respx.mocks.AbstractRequestMocker.mock` | دالة |
| `ريسبكس_موكس_موكير` | `respx.mocks.Mocker` | دالة |
| `ريسبكس_موكس_موكير_أضف_تارجيتس` | `respx.mocks.Mocker.add_targets` | دالة |
| `ريسبكس_موكس_موكير_إيقاف` | `respx.mocks.Mocker.stop` | دالة |
| `ريسبكس_موكس_موكير_احذف_تارجيتس` | `respx.mocks.Mocker.remove_targets` | دالة |
| `ريسبكس_موكس_موكير_اسينك_هاندلير` | `respx.mocks.Mocker.async_handler` | دالة |
| `ريسبكس_موكس_موكير_بدء` | `respx.mocks.Mocker.start` | دالة |
| `ريسبكس_موكس_موكير_ريجيستير` | `respx.mocks.Mocker.register` | دالة |
| `ريسبكس_موكس_موكير_ريستارت` | `respx.mocks.Mocker.restart` | دالة |
| `ريسبكس_موكس_موكير_موك` | `respx.mocks.Mocker.mock` | دالة |
| `ريسبكس_موكس_موكير_هاندلير` | `respx.mocks.Mocker.handler` | دالة |
| `ريسبكس_موكس_موكير_ونريجيستير` | `respx.mocks.Mocker.unregister` | دالة |
| `ريسبكس_هاندليرس_ASGI_هاندلير` | `respx.handlers.ASGIHandler` | دالة |
| `ريسبكس_هاندليرس_WSGI_هاندلير` | `respx.handlers.WSGIHandler` | دالة |
| `ريسبكس_هاندليرس_اسينك_ترانسبورت_هاندلير` | `respx.handlers.AsyncTransportHandler` | دالة |
| `ريسبكس_هاندليرس_ترانسبورت_هاندلير` | `respx.handlers.TransportHandler` | دالة |
| `ريسبكس_وتيلس_ديكود_بيانات` | `respx.utils.decode_data` | دالة |
| `ريسبكس_وتيلس_ضبط_كوكي` | `respx.utils.SetCookie` | دالة |
| `ريسبكس_وتيلس_مولتي_عناصر` | `respx.utils.MultiItems` | دالة |
| `ريسبكس_وتيلس_مولتي_عناصر_ألحق` | `respx.utils.MultiItems.append` | دالة |
| `ريسبكس_وتيلس_مولتي_عناصر_جلب_قائمة` | `respx.utils.MultiItems.get_list` | دالة |
| `ريسبكس_وتيلس_مولتي_عناصر_مولتي_عناصر` | `respx.utils.MultiItems.multi_items` | دالة |
| `ريسبكس_ترانسبورتس_TYPE_تشيكينج` | `respx.transports.TYPE_CHECKING` | ثابت |
| `ريسبكس_موكس_TYPE_تشيكينج` | `respx.mocks.TYPE_CHECKING` | ثابت |
| `ريسبكس_موكس_افتراضي_موكير` | `respx.mocks.DEFAULT_MOCKER` | ثابت |

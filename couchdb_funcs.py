"""مولّد تلقائياً — مكتبة couchdb لـ APL.

قاعدة CouchDB.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية couchdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COUCHDB_FUNCS = {
    "كاوتش_دي_بي_تولس_حمّل_حمّل_دب": "couchdb.tools.load.load_db",
    "كاوتش_دي_بي_تولس_حمّل_مين": "couchdb.tools.load.main",
    "كاوتش_دي_بي_تولس_ريبليكات_فيندباث": "couchdb.tools.replicate.findpath",
    "كاوتش_دي_بي_تولس_ريبليكات_مين": "couchdb.tools.replicate.main",
    "كاوتش_دي_بي_تولس_فرّغ_فرّغ_دب": "couchdb.tools.dump.dump_db",
    "كاوتش_دي_بي_تولس_فرّغ_فرّغ_دوكس": "couchdb.tools.dump.dump_docs",
    "كاوتش_دي_بي_تولس_فرّغ_مين": "couchdb.tools.dump.main",
    "كاوتش_دي_بي_جسون_ديكود": "couchdb.json.decode",
    "كاوتش_دي_بي_جسون_وس": "couchdb.json.use",
    "كاوتش_دي_بي_جسون_ينكود": "couchdb.json.encode",
    "كاوتش_دي_بي_ديسيجن_عرض_ديفينيتيون": "couchdb.design.ViewDefinition",
    "كاوتش_دي_بي_ديسيجن_عرض_ديفينيتيون_تزامن": "couchdb.design.ViewDefinition.sync",
    "كاوتش_دي_بي_ديسيجن_عرض_ديفينيتيون_تزامن_كثير": "couchdb.design.ViewDefinition.sync_many",
    "كاوتش_دي_بي_ديسيجن_عرض_ديفينيتيون_جلب_دوك": "couchdb.design.ViewDefinition.get_doc",
    "كاوتش_دي_بي_عرض_شغّل": "couchdb.view.run",
    "كاوتش_دي_بي_عرض_مين": "couchdb.view.main",
    "كاوتش_دي_بي_كلينت_بيرمانينت_عرض": "couchdb.client.PermanentView",
    "كاوتش_دي_بي_كلينت_تيمبوراري_عرض": "couchdb.client.TemporaryView",
    "كاوتش_دي_بي_كلينت_داتاباس": "couchdb.client.Database",
    "كاوتش_دي_بي_كلينت_داتاباس_إنشاء": "couchdb.client.Database.create",
    "كاوتش_دي_بي_كلينت_داتاباس_احذف": "couchdb.client.Database.delete",
    "كاوتش_دي_بي_كلينت_داتاباس_احذف_اتاتشمينت": "couchdb.client.Database.delete_attachment",
    "كاوتش_دي_بي_كلينت_داتاباس_انسخ": "couchdb.client.Database.copy",
    "كاوتش_دي_بي_كلينت_داتاباس_بوت_اتاتشمينت": "couchdb.client.Database.put_attachment",
    "كاوتش_دي_بي_كلينت_داتاباس_بورج": "couchdb.client.Database.purge",
    "كاوتش_دي_بي_كلينت_داتاباس_تشانجيس": "couchdb.client.Database.changes",
    "كاوتش_دي_بي_كلينت_داتاباس_جد": "couchdb.client.Database.find",
    "كاوتش_دي_بي_كلينت_داتاباس_جلب": "couchdb.client.Database.get",
    "كاوتش_دي_بي_كلينت_داتاباس_جلب_اتاتشمينت": "couchdb.client.Database.get_attachment",
    "كاوتش_دي_بي_كلينت_داتاباس_حدّث": "couchdb.client.Database.update",
    "كاوتش_دي_بي_كلينت_داتاباس_حدّث_دوك": "couchdb.client.Database.update_doc",
    "كاوتش_دي_بي_كلينت_داتاباس_ريفيسيونس": "couchdb.client.Database.revisions",
    "كاوتش_دي_بي_كلينت_داتاباس_ساف": "couchdb.client.Database.save",
    "كاوتش_دي_بي_كلينت_داتاباس_شو": "couchdb.client.Database.show",
    "كاوتش_دي_بي_كلينت_داتاباس_عرض": "couchdb.client.Database.view",
    "كاوتش_دي_بي_كلينت_داتاباس_فهرس": "couchdb.client.Database.index",
    "كاوتش_دي_بي_كلينت_داتاباس_قائمة": "couchdb.client.Database.list",
    "كاوتش_دي_بي_كلينت_داتاباس_كلينوب": "couchdb.client.Database.cleanup",
    "كاوتش_دي_بي_كلينت_داتاباس_كومباكت": "couchdb.client.Database.compact",
    "كاوتش_دي_بي_كلينت_داتاباس_كوميت": "couchdb.client.Database.commit",
    "كاوتش_دي_بي_كلينت_داتاباس_كويري": "couchdb.client.Database.query",
    "كاوتش_دي_بي_كلينت_داتاباس_معلومات": "couchdb.client.Database.info",
    "كاوتش_دي_بي_كلينت_داتاباس_يتيرفيو": "couchdb.client.Database.iterview",
    "كاوتش_دي_بي_كلينت_داتاباس_يكسبلين": "couchdb.client.Database.explain",
    "كاوتش_دي_بي_كلينت_دوكومينت": "couchdb.client.Document",
    "كاوتش_دي_بي_كلينت_رو": "couchdb.client.Row",
    "كاوتش_دي_بي_كلينت_سيرفير": "couchdb.client.Server",
    "كاوتش_دي_بي_كلينت_سيرفير_أضف_وسير": "couchdb.client.Server.add_user",
    "كاوتش_دي_بي_كلينت_سيرفير_إحصاءات": "couchdb.client.Server.stats",
    "كاوتش_دي_بي_كلينت_سيرفير_إعداد": "couchdb.client.Server.config",
    "كاوتش_دي_بي_كلينت_سيرفير_إنشاء": "couchdb.client.Server.create",
    "كاوتش_دي_بي_كلينت_سيرفير_احذف": "couchdb.client.Server.delete",
    "كاوتش_دي_بي_كلينت_سيرفير_احذف_وسير": "couchdb.client.Server.remove_user",
    "كاوتش_دي_بي_كلينت_سيرفير_تاسكس": "couchdb.client.Server.tasks",
    "كاوتش_دي_بي_كلينت_سيرفير_ريبليكات": "couchdb.client.Server.replicate",
    "كاوتش_دي_بي_كلينت_سيرفير_فيرسيون": "couchdb.client.Server.version",
    "كاوتش_دي_بي_كلينت_سيرفير_فيرسيون_معلومات": "couchdb.client.Server.version_info",
    "كاوتش_دي_بي_كلينت_سيرفير_فيريفي_توكين": "couchdb.client.Server.verify_token",
    "كاوتش_دي_بي_كلينت_سيرفير_لوجاوت": "couchdb.client.Server.logout",
    "كاوتش_دي_بي_كلينت_سيرفير_لوجين": "couchdb.client.Server.login",
    "كاوتش_دي_بي_كلينت_سيرفير_ويدس": "couchdb.client.Server.uuids",
    "كاوتش_دي_بي_كلينت_عرض": "couchdb.client.View",
    "كاوتش_دي_بي_كلينت_عرض_ريسولتس": "couchdb.client.ViewResults",
    "كاوتش_دي_بي_كلينت_ينديكسيس": "couchdb.client.Indexes",
    "كاوتش_دي_بي_لودير_حمّل_ديسيجن_دوك": "couchdb.loader.load_design_doc",
    "كاوتش_دي_بي_لودير_دوبليكات_مفتاح_خطأ": "couchdb.loader.DuplicateKeyError",
    "كاوتش_دي_بي_لودير_مين": "couchdb.loader.main",
    "كاوتش_دي_بي_مابينج_بولين_فيلد": "couchdb.mapping.BooleanField",
    "كاوتش_دي_بي_مابينج_تاريخ_فيلد": "couchdb.mapping.DateField",
    "كاوتش_دي_بي_مابينج_تاريخ_وقت_فيلد": "couchdb.mapping.DateTimeField",
    "كاوتش_دي_بي_مابينج_دوكومينت": "couchdb.mapping.Document",
    "كاوتش_دي_بي_مابينج_دوكومينت_حمّل": "couchdb.mapping.Document.load",
    "كاوتش_دي_بي_مابينج_دوكومينت_ستور": "couchdb.mapping.Document.store",
    "كاوتش_دي_بي_مابينج_دوكومينت_عرض": "couchdb.mapping.Document.view",
    "كاوتش_دي_بي_مابينج_دوكومينت_عناصر": "couchdb.mapping.Document.items",
    "كاوتش_دي_بي_مابينج_دوكومينت_كويري": "couchdb.mapping.Document.query",
    "كاوتش_دي_بي_مابينج_دوكومينت_ميتا": "couchdb.mapping.DocumentMeta",
    "كاوتش_دي_بي_مابينج_دوكومينت_ميتا_كلاس": "couchdb.mapping.DocumentMetaClass",
    "كاوتش_دي_بي_مابينج_ديسيمال_فيلد": "couchdb.mapping.DecimalField",
    "كاوتش_دي_بي_مابينج_عرض_فيلد": "couchdb.mapping.ViewField",
    "كاوتش_دي_بي_مابينج_عرض_فيلد_ديفين": "couchdb.mapping.ViewField.define",
    "كاوتش_دي_بي_مابينج_عشري_فيلد": "couchdb.mapping.FloatField",
    "كاوتش_دي_بي_مابينج_فيلد": "couchdb.mapping.Field",
    "كاوتش_دي_بي_مابينج_قائمة_فيلد": "couchdb.mapping.ListField",
    "كاوتش_دي_بي_مابينج_قاموس_فيلد": "couchdb.mapping.DictField",
    "كاوتش_دي_بي_مابينج_لونج_فيلد": "couchdb.mapping.LongField",
    "كاوتش_دي_بي_مابينج_مابينج": "couchdb.mapping.Mapping",
    "كاوتش_دي_بي_مابينج_مابينج_بويلد": "couchdb.mapping.Mapping.build",
    "كاوتش_دي_بي_مابينج_مابينج_جلب": "couchdb.mapping.Mapping.get",
    "كاوتش_دي_بي_مابينج_مابينج_ضبط_افتراضي": "couchdb.mapping.Mapping.setdefault",
    "كاوتش_دي_بي_مابينج_مابينج_ميتا": "couchdb.mapping.MappingMeta",
    "كاوتش_دي_بي_مابينج_مابينج_ميتا_كلاس": "couchdb.mapping.MappingMetaClass",
    "كاوتش_دي_بي_مابينج_مابينج_وراب": "couchdb.mapping.Mapping.wrap",
    "كاوتش_دي_بي_مابينج_مابينج_ونوراب": "couchdb.mapping.Mapping.unwrap",
    "كاوتش_دي_بي_مابينج_نص_فيلد": "couchdb.mapping.TextField",
    "كاوتش_دي_بي_مابينج_وقت_فيلد": "couchdb.mapping.TimeField",
    "كاوتش_دي_بي_مابينج_ينتيجير_فيلد": "couchdb.mapping.IntegerField",
    "كاوتش_دي_بي_مولتيبارت_اقرأ_مولتيبارت": "couchdb.multipart.read_multipart",
    "كاوتش_دي_بي_مولتيبارت_اكتب_مولتيبارت": "couchdb.multipart.write_multipart",
    "كاوتش_دي_بي_مولتيبارت_مولتيبارت_وريتير": "couchdb.multipart.MultipartWriter",
    "كاوتش_دي_بي_مولتيبارت_مولتيبارت_وريتير_أضف": "couchdb.multipart.MultipartWriter.add",
    "كاوتش_دي_بي_مولتيبارت_مولتيبارت_وريتير_أغلق": "couchdb.multipart.MultipartWriter.close",
    "كاوتش_دي_بي_مولتيبارت_مولتيبارت_وريتير_افتح": "couchdb.multipart.MultipartWriter.open",
    "كاوتش_دي_بي_هتب_HTTP_خطأ": "couchdb.http.HTTPError",
    "كاوتش_دي_بي_هتب_باسيك_اوث": "couchdb.http.basic_auth",
    "كاوتش_دي_بي_هتب_بريكونديتيون_فيليد": "couchdb.http.PreconditionFailed",
    "كاوتش_دي_بي_هتب_ذاكرة_مؤقتة": "couchdb.http.Cache",
    "كاوتش_دي_بي_هتب_ذاكرة_مؤقتة_احذف": "couchdb.http.Cache.remove",
    "كاوتش_دي_بي_هتب_ذاكرة_مؤقتة_بوت": "couchdb.http.Cache.put",
    "كاوتش_دي_بي_هتب_ذاكرة_مؤقتة_جلب": "couchdb.http.Cache.get",
    "كاوتش_دي_بي_هتب_ذاكرة_مؤقتة_رتّب": "couchdb.http.cache_sort",
    "كاوتش_دي_بي_هتب_ريديريكت_حد": "couchdb.http.RedirectLimit",
    "كاوتش_دي_بي_هتب_ريساورك": "couchdb.http.Resource",
    "كاوتش_دي_بي_هتب_ريساورك_احذف": "couchdb.http.Resource.delete",
    "كاوتش_دي_بي_هتب_ريساورك_احذف_جسون": "couchdb.http.Resource.delete_json",
    "كاوتش_دي_بي_هتب_ريساورك_بوت": "couchdb.http.Resource.put",
    "كاوتش_دي_بي_هتب_ريساورك_بوت_جسون": "couchdb.http.Resource.put_json",
    "كاوتش_دي_بي_هتب_ريساورك_بوست": "couchdb.http.Resource.post",
    "كاوتش_دي_بي_هتب_ريساورك_بوست_جسون": "couchdb.http.Resource.post_json",
    "كاوتش_دي_بي_هتب_ريساورك_جلب": "couchdb.http.Resource.get",
    "كاوتش_دي_بي_هتب_ريساورك_جلب_جسون": "couchdb.http.Resource.get_json",
    "كاوتش_دي_بي_هتب_ريساورك_رأس": "couchdb.http.Resource.head",
    "كاوتش_دي_بي_هتب_ريساورك_كونفليكت": "couchdb.http.ResourceConflict",
    "كاوتش_دي_بي_هتب_ريساورك_نوت_فاوند": "couchdb.http.ResourceNotFound",
    "كاوتش_دي_بي_هتب_ريسبونس_بودي": "couchdb.http.ResponseBody",
    "كاوتش_دي_بي_هتب_ريسبونس_بودي_أغلق": "couchdb.http.ResponseBody.close",
    "كاوتش_دي_بي_هتب_ريسبونس_بودي_اقرأ": "couchdb.http.ResponseBody.read",
    "كاوتش_دي_بي_هتب_ريسبونس_بودي_يتيرتشونكس": "couchdb.http.ResponseBody.iterchunks",
    "كاوتش_دي_بي_هتب_سيرفير_خطأ": "couchdb.http.ServerError",
    "كاوتش_دي_بي_هتب_سيسيون": "couchdb.http.Session",
    "كاوتش_دي_بي_هتب_سيسيون_ديسابل_سل_فيريفيكاتيون": "couchdb.http.Session.disable_ssl_verification",
    "كاوتش_دي_بي_هتب_سيسيون_ريكويست": "couchdb.http.Session.request",
    "كاوتش_دي_بي_هتب_فوربيدين": "couchdb.http.Forbidden",
    "كاوتش_دي_بي_هتب_كوت": "couchdb.http.quote",
    "كاوتش_دي_بي_هتب_كونيكتيون_بول": "couchdb.http.ConnectionPool",
    "كاوتش_دي_بي_هتب_كونيكتيون_بول_جلب": "couchdb.http.ConnectionPool.get",
    "كاوتش_دي_بي_هتب_كونيكتيون_بول_ريليس": "couchdb.http.ConnectionPool.release",
    "كاوتش_دي_بي_هتب_ورلجوين": "couchdb.http.urljoin",
    "كاوتش_دي_بي_هتب_ورلينكود": "couchdb.http.urlencode",
    "كاوتش_دي_بي_هتب_وناوثوريزيد": "couchdb.http.Unauthorized",
    "كاوتش_دي_بي_هتب_يكستراكت_كريدينتيالس": "couchdb.http.extract_credentials",
    "كاوتش_دي_بي_هتب_ينسيكور_HTTPS_كونيكتيون": "couchdb.http.InsecureHTTPSConnection",
    "كاوتش_دي_بي_وتيل_3_فونكود": "couchdb.util3.funcode",
    "كاوتش_دي_بي_وتيل_بيكسيك": "couchdb.util.pyexec",
}

COUCHDB_CONSTS = {
    "كاوتش_دي_بي_تولس_حمّل_فيرسيون": "couchdb.tools.load.VERSION",
    "كاوتش_دي_بي_تولس_فرّغ_BULK_SIZE": "couchdb.tools.dump.BULK_SIZE",
    "كاوتش_دي_بي_تولس_فرّغ_فيرسيون": "couchdb.tools.dump.VERSION",
    "كاوتش_دي_بي_عرض_BOM_UTF8": "couchdb.view.BOM_UTF8",
    "كاوتش_دي_بي_كلينت_افتراضي_BASE_URL": "couchdb.client.DEFAULT_BASE_URL",
    "كاوتش_دي_بي_مولتيبارت_CRLF": "couchdb.multipart.CRLF",
    "كاوتش_دي_بي_هتب_CHUNK_SIZE": "couchdb.http.CHUNK_SIZE",
}

IMPORT_MODULES = ['couchdb', 'couchdb.client', 'couchdb.design', 'couchdb.http', 'couchdb.json', 'couchdb.loader', 'couchdb.mapping', 'couchdb.multipart', 'couchdb.tools.dump', 'couchdb.tools.load', 'couchdb.tools.replicate', 'couchdb.util', 'couchdb.util3', 'couchdb.view']
IMPORT_CHECK = r"(?<![\w.])(?:couchdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COUCHDB_HELP = [
    "# couchdb - قاعدة CouchDB",
]

_COUCHDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _couchdb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COUCHDB_CONSTS:
        return COUCHDB_CONSTS[word]
    if word in COUCHDB_FUNCS:
        return COUCHDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COUCHDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COUCHDB_TOKEN.sub(_couchdb_replace, text)

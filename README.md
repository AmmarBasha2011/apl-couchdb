Last updated: 2026-12-02

# مكتبة couchdb للغة APL

قاعدة CouchDB. كلمات عربية للغة APL تلف حزمة Python الحقيقية `couchdb`.

## التثبيت

```
عمار مكتبة تحميل couchdb
```

أو من داخل مشروعك:

```apl
استورد couchdb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `couchdb`، فلازم تكون متسطبة:

```
pip install CouchDB
```

## الكلمات اللي بتضيفها

**151 عنصراً عربياً** (الدوال: 144، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاوتش_دي_بي_تولس_حمّل_حمّل_دب` | `couchdb.tools.load.load_db` | دالة |
| `كاوتش_دي_بي_تولس_حمّل_مين` | `couchdb.tools.load.main` | دالة |
| `كاوتش_دي_بي_تولس_ريبليكات_فيندباث` | `couchdb.tools.replicate.findpath` | دالة |
| `كاوتش_دي_بي_تولس_ريبليكات_مين` | `couchdb.tools.replicate.main` | دالة |
| `كاوتش_دي_بي_تولس_فرّغ_فرّغ_دب` | `couchdb.tools.dump.dump_db` | دالة |
| `كاوتش_دي_بي_تولس_فرّغ_فرّغ_دوكس` | `couchdb.tools.dump.dump_docs` | دالة |
| `كاوتش_دي_بي_تولس_فرّغ_مين` | `couchdb.tools.dump.main` | دالة |
| `كاوتش_دي_بي_جسون_ديكود` | `couchdb.json.decode` | دالة |
| `كاوتش_دي_بي_جسون_وس` | `couchdb.json.use` | دالة |
| `كاوتش_دي_بي_جسون_ينكود` | `couchdb.json.encode` | دالة |
| `كاوتش_دي_بي_ديسيجن_عرض_ديفينيتيون` | `couchdb.design.ViewDefinition` | دالة |
| `كاوتش_دي_بي_ديسيجن_عرض_ديفينيتيون_تزامن` | `couchdb.design.ViewDefinition.sync` | دالة |
| `كاوتش_دي_بي_ديسيجن_عرض_ديفينيتيون_تزامن_كثير` | `couchdb.design.ViewDefinition.sync_many` | دالة |
| `كاوتش_دي_بي_ديسيجن_عرض_ديفينيتيون_جلب_دوك` | `couchdb.design.ViewDefinition.get_doc` | دالة |
| `كاوتش_دي_بي_عرض_شغّل` | `couchdb.view.run` | دالة |
| `كاوتش_دي_بي_عرض_مين` | `couchdb.view.main` | دالة |
| `كاوتش_دي_بي_كلينت_بيرمانينت_عرض` | `couchdb.client.PermanentView` | دالة |
| `كاوتش_دي_بي_كلينت_تيمبوراري_عرض` | `couchdb.client.TemporaryView` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس` | `couchdb.client.Database` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_إنشاء` | `couchdb.client.Database.create` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_احذف` | `couchdb.client.Database.delete` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_احذف_اتاتشمينت` | `couchdb.client.Database.delete_attachment` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_انسخ` | `couchdb.client.Database.copy` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_بوت_اتاتشمينت` | `couchdb.client.Database.put_attachment` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_بورج` | `couchdb.client.Database.purge` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_تشانجيس` | `couchdb.client.Database.changes` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_جد` | `couchdb.client.Database.find` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_جلب` | `couchdb.client.Database.get` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_جلب_اتاتشمينت` | `couchdb.client.Database.get_attachment` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_حدّث` | `couchdb.client.Database.update` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_حدّث_دوك` | `couchdb.client.Database.update_doc` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_ريفيسيونس` | `couchdb.client.Database.revisions` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_ساف` | `couchdb.client.Database.save` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_شو` | `couchdb.client.Database.show` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_عرض` | `couchdb.client.Database.view` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_فهرس` | `couchdb.client.Database.index` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_قائمة` | `couchdb.client.Database.list` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_كلينوب` | `couchdb.client.Database.cleanup` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_كومباكت` | `couchdb.client.Database.compact` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_كوميت` | `couchdb.client.Database.commit` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_كويري` | `couchdb.client.Database.query` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_معلومات` | `couchdb.client.Database.info` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_يتيرفيو` | `couchdb.client.Database.iterview` | دالة |
| `كاوتش_دي_بي_كلينت_داتاباس_يكسبلين` | `couchdb.client.Database.explain` | دالة |
| `كاوتش_دي_بي_كلينت_دوكومينت` | `couchdb.client.Document` | دالة |
| `كاوتش_دي_بي_كلينت_رو` | `couchdb.client.Row` | دالة |
| `كاوتش_دي_بي_كلينت_سيرفير` | `couchdb.client.Server` | دالة |
| `كاوتش_دي_بي_كلينت_سيرفير_أضف_وسير` | `couchdb.client.Server.add_user` | دالة |
| `كاوتش_دي_بي_كلينت_سيرفير_إحصاءات` | `couchdb.client.Server.stats` | دالة |
| `كاوتش_دي_بي_كلينت_سيرفير_إعداد` | `couchdb.client.Server.config` | دالة |
| `كاوتش_دي_بي_كلينت_سيرفير_إنشاء` | `couchdb.client.Server.create` | دالة |
| `كاوتش_دي_بي_كلينت_سيرفير_احذف` | `couchdb.client.Server.delete` | دالة |
| `كاوتش_دي_بي_كلينت_سيرفير_احذف_وسير` | `couchdb.client.Server.remove_user` | دالة |
| `كاوتش_دي_بي_كلينت_سيرفير_تاسكس` | `couchdb.client.Server.tasks` | دالة |
| `كاوتش_دي_بي_كلينت_سيرفير_ريبليكات` | `couchdb.client.Server.replicate` | دالة |
| `كاوتش_دي_بي_كلينت_سيرفير_فيرسيون` | `couchdb.client.Server.version` | دالة |
| `كاوتش_دي_بي_كلينت_سيرفير_فيرسيون_معلومات` | `couchdb.client.Server.version_info` | دالة |
| `كاوتش_دي_بي_كلينت_سيرفير_فيريفي_توكين` | `couchdb.client.Server.verify_token` | دالة |
| `كاوتش_دي_بي_كلينت_سيرفير_لوجاوت` | `couchdb.client.Server.logout` | دالة |
| `كاوتش_دي_بي_كلينت_سيرفير_لوجين` | `couchdb.client.Server.login` | دالة |
| `كاوتش_دي_بي_كلينت_سيرفير_ويدس` | `couchdb.client.Server.uuids` | دالة |
| `كاوتش_دي_بي_كلينت_عرض` | `couchdb.client.View` | دالة |
| `كاوتش_دي_بي_كلينت_عرض_ريسولتس` | `couchdb.client.ViewResults` | دالة |
| `كاوتش_دي_بي_كلينت_ينديكسيس` | `couchdb.client.Indexes` | دالة |
| `كاوتش_دي_بي_لودير_حمّل_ديسيجن_دوك` | `couchdb.loader.load_design_doc` | دالة |
| `كاوتش_دي_بي_لودير_دوبليكات_مفتاح_خطأ` | `couchdb.loader.DuplicateKeyError` | دالة |
| `كاوتش_دي_بي_لودير_مين` | `couchdb.loader.main` | دالة |
| `كاوتش_دي_بي_مابينج_بولين_فيلد` | `couchdb.mapping.BooleanField` | دالة |
| `كاوتش_دي_بي_مابينج_تاريخ_فيلد` | `couchdb.mapping.DateField` | دالة |
| `كاوتش_دي_بي_مابينج_تاريخ_وقت_فيلد` | `couchdb.mapping.DateTimeField` | دالة |
| `كاوتش_دي_بي_مابينج_دوكومينت` | `couchdb.mapping.Document` | دالة |
| `كاوتش_دي_بي_مابينج_دوكومينت_حمّل` | `couchdb.mapping.Document.load` | دالة |
| `كاوتش_دي_بي_مابينج_دوكومينت_ستور` | `couchdb.mapping.Document.store` | دالة |
| `كاوتش_دي_بي_مابينج_دوكومينت_عرض` | `couchdb.mapping.Document.view` | دالة |
| `كاوتش_دي_بي_مابينج_دوكومينت_عناصر` | `couchdb.mapping.Document.items` | دالة |
| `كاوتش_دي_بي_مابينج_دوكومينت_كويري` | `couchdb.mapping.Document.query` | دالة |
| `كاوتش_دي_بي_مابينج_دوكومينت_ميتا` | `couchdb.mapping.DocumentMeta` | دالة |
| `كاوتش_دي_بي_مابينج_دوكومينت_ميتا_كلاس` | `couchdb.mapping.DocumentMetaClass` | دالة |
| `كاوتش_دي_بي_مابينج_ديسيمال_فيلد` | `couchdb.mapping.DecimalField` | دالة |
| `كاوتش_دي_بي_مابينج_عرض_فيلد` | `couchdb.mapping.ViewField` | دالة |
| `كاوتش_دي_بي_مابينج_عرض_فيلد_ديفين` | `couchdb.mapping.ViewField.define` | دالة |
| `كاوتش_دي_بي_مابينج_عشري_فيلد` | `couchdb.mapping.FloatField` | دالة |
| `كاوتش_دي_بي_مابينج_فيلد` | `couchdb.mapping.Field` | دالة |
| `كاوتش_دي_بي_مابينج_قائمة_فيلد` | `couchdb.mapping.ListField` | دالة |
| `كاوتش_دي_بي_مابينج_قاموس_فيلد` | `couchdb.mapping.DictField` | دالة |
| `كاوتش_دي_بي_مابينج_لونج_فيلد` | `couchdb.mapping.LongField` | دالة |
| `كاوتش_دي_بي_مابينج_مابينج` | `couchdb.mapping.Mapping` | دالة |
| `كاوتش_دي_بي_مابينج_مابينج_بويلد` | `couchdb.mapping.Mapping.build` | دالة |
| `كاوتش_دي_بي_مابينج_مابينج_جلب` | `couchdb.mapping.Mapping.get` | دالة |
| `كاوتش_دي_بي_مابينج_مابينج_ضبط_افتراضي` | `couchdb.mapping.Mapping.setdefault` | دالة |
| `كاوتش_دي_بي_مابينج_مابينج_ميتا` | `couchdb.mapping.MappingMeta` | دالة |
| `كاوتش_دي_بي_مابينج_مابينج_ميتا_كلاس` | `couchdb.mapping.MappingMetaClass` | دالة |
| `كاوتش_دي_بي_مابينج_مابينج_وراب` | `couchdb.mapping.Mapping.wrap` | دالة |
| `كاوتش_دي_بي_مابينج_مابينج_ونوراب` | `couchdb.mapping.Mapping.unwrap` | دالة |
| `كاوتش_دي_بي_مابينج_نص_فيلد` | `couchdb.mapping.TextField` | دالة |
| `كاوتش_دي_بي_مابينج_وقت_فيلد` | `couchdb.mapping.TimeField` | دالة |
| `كاوتش_دي_بي_مابينج_ينتيجير_فيلد` | `couchdb.mapping.IntegerField` | دالة |
| `كاوتش_دي_بي_مولتيبارت_اقرأ_مولتيبارت` | `couchdb.multipart.read_multipart` | دالة |
| `كاوتش_دي_بي_مولتيبارت_اكتب_مولتيبارت` | `couchdb.multipart.write_multipart` | دالة |
| `كاوتش_دي_بي_مولتيبارت_مولتيبارت_وريتير` | `couchdb.multipart.MultipartWriter` | دالة |
| `كاوتش_دي_بي_مولتيبارت_مولتيبارت_وريتير_أضف` | `couchdb.multipart.MultipartWriter.add` | دالة |
| `كاوتش_دي_بي_مولتيبارت_مولتيبارت_وريتير_أغلق` | `couchdb.multipart.MultipartWriter.close` | دالة |
| `كاوتش_دي_بي_مولتيبارت_مولتيبارت_وريتير_افتح` | `couchdb.multipart.MultipartWriter.open` | دالة |
| `كاوتش_دي_بي_هتب_HTTP_خطأ` | `couchdb.http.HTTPError` | دالة |
| `كاوتش_دي_بي_هتب_باسيك_اوث` | `couchdb.http.basic_auth` | دالة |
| `كاوتش_دي_بي_هتب_بريكونديتيون_فيليد` | `couchdb.http.PreconditionFailed` | دالة |
| `كاوتش_دي_بي_هتب_ذاكرة_مؤقتة` | `couchdb.http.Cache` | دالة |
| `كاوتش_دي_بي_هتب_ذاكرة_مؤقتة_احذف` | `couchdb.http.Cache.remove` | دالة |
| `كاوتش_دي_بي_هتب_ذاكرة_مؤقتة_بوت` | `couchdb.http.Cache.put` | دالة |
| `كاوتش_دي_بي_هتب_ذاكرة_مؤقتة_جلب` | `couchdb.http.Cache.get` | دالة |
| `كاوتش_دي_بي_هتب_ذاكرة_مؤقتة_رتّب` | `couchdb.http.cache_sort` | دالة |
| `كاوتش_دي_بي_هتب_ريديريكت_حد` | `couchdb.http.RedirectLimit` | دالة |
| `كاوتش_دي_بي_هتب_ريساورك` | `couchdb.http.Resource` | دالة |
| `كاوتش_دي_بي_هتب_ريساورك_احذف` | `couchdb.http.Resource.delete` | دالة |
| `كاوتش_دي_بي_هتب_ريساورك_احذف_جسون` | `couchdb.http.Resource.delete_json` | دالة |
| `كاوتش_دي_بي_هتب_ريساورك_بوت` | `couchdb.http.Resource.put` | دالة |
| `كاوتش_دي_بي_هتب_ريساورك_بوت_جسون` | `couchdb.http.Resource.put_json` | دالة |
| `كاوتش_دي_بي_هتب_ريساورك_بوست` | `couchdb.http.Resource.post` | دالة |
| `كاوتش_دي_بي_هتب_ريساورك_بوست_جسون` | `couchdb.http.Resource.post_json` | دالة |
| `كاوتش_دي_بي_هتب_ريساورك_جلب` | `couchdb.http.Resource.get` | دالة |
| `كاوتش_دي_بي_هتب_ريساورك_جلب_جسون` | `couchdb.http.Resource.get_json` | دالة |
| `كاوتش_دي_بي_هتب_ريساورك_رأس` | `couchdb.http.Resource.head` | دالة |
| `كاوتش_دي_بي_هتب_ريساورك_كونفليكت` | `couchdb.http.ResourceConflict` | دالة |
| `كاوتش_دي_بي_هتب_ريساورك_نوت_فاوند` | `couchdb.http.ResourceNotFound` | دالة |
| `كاوتش_دي_بي_هتب_ريسبونس_بودي` | `couchdb.http.ResponseBody` | دالة |
| `كاوتش_دي_بي_هتب_ريسبونس_بودي_أغلق` | `couchdb.http.ResponseBody.close` | دالة |
| `كاوتش_دي_بي_هتب_ريسبونس_بودي_اقرأ` | `couchdb.http.ResponseBody.read` | دالة |
| `كاوتش_دي_بي_هتب_ريسبونس_بودي_يتيرتشونكس` | `couchdb.http.ResponseBody.iterchunks` | دالة |
| `كاوتش_دي_بي_هتب_سيرفير_خطأ` | `couchdb.http.ServerError` | دالة |
| `كاوتش_دي_بي_هتب_سيسيون` | `couchdb.http.Session` | دالة |
| `كاوتش_دي_بي_هتب_سيسيون_ديسابل_سل_فيريفيكاتيون` | `couchdb.http.Session.disable_ssl_verification` | دالة |
| `كاوتش_دي_بي_هتب_سيسيون_ريكويست` | `couchdb.http.Session.request` | دالة |
| `كاوتش_دي_بي_هتب_فوربيدين` | `couchdb.http.Forbidden` | دالة |
| `كاوتش_دي_بي_هتب_كوت` | `couchdb.http.quote` | دالة |
| `كاوتش_دي_بي_هتب_كونيكتيون_بول` | `couchdb.http.ConnectionPool` | دالة |
| `كاوتش_دي_بي_هتب_كونيكتيون_بول_جلب` | `couchdb.http.ConnectionPool.get` | دالة |
| `كاوتش_دي_بي_هتب_كونيكتيون_بول_ريليس` | `couchdb.http.ConnectionPool.release` | دالة |
| `كاوتش_دي_بي_هتب_ورلجوين` | `couchdb.http.urljoin` | دالة |
| `كاوتش_دي_بي_هتب_ورلينكود` | `couchdb.http.urlencode` | دالة |
| `كاوتش_دي_بي_هتب_وناوثوريزيد` | `couchdb.http.Unauthorized` | دالة |
| `كاوتش_دي_بي_هتب_يكستراكت_كريدينتيالس` | `couchdb.http.extract_credentials` | دالة |
| `كاوتش_دي_بي_هتب_ينسيكور_HTTPS_كونيكتيون` | `couchdb.http.InsecureHTTPSConnection` | دالة |
| `كاوتش_دي_بي_وتيل_3_فونكود` | `couchdb.util3.funcode` | دالة |
| `كاوتش_دي_بي_وتيل_بيكسيك` | `couchdb.util.pyexec` | دالة |
| `كاوتش_دي_بي_تولس_حمّل_فيرسيون` | `couchdb.tools.load.VERSION` | ثابت |
| `كاوتش_دي_بي_تولس_فرّغ_BULK_SIZE` | `couchdb.tools.dump.BULK_SIZE` | ثابت |
| `كاوتش_دي_بي_تولس_فرّغ_فيرسيون` | `couchdb.tools.dump.VERSION` | ثابت |
| `كاوتش_دي_بي_عرض_BOM_UTF8` | `couchdb.view.BOM_UTF8` | ثابت |
| `كاوتش_دي_بي_كلينت_افتراضي_BASE_URL` | `couchdb.client.DEFAULT_BASE_URL` | ثابت |
| `كاوتش_دي_بي_مولتيبارت_CRLF` | `couchdb.multipart.CRLF` | ثابت |
| `كاوتش_دي_بي_هتب_CHUNK_SIZE` | `couchdb.http.CHUNK_SIZE` | ثابت |

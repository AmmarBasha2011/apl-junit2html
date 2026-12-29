Last updated: 2026-12-04

# مكتبة junit2html للغة APL

مكتبة junit2htmlreport للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `junit2htmlreport`.

## التثبيت

```
عمار مكتبة تحميل junit2html
```

أو من داخل مشروعك:

```apl
استورد junit2htmlreport
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `junit2htmlreport`، فلازم تكون متسطبة:

```
pip install junit2html
```

## الكلمات اللي بتضيفها

**94 عنصراً عربياً** (الدوال: 68، الثوابت: 26).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جونيت_2_هتملريبورت_بارسير_إلى_جونيت_كسمل_أساس` | `junit2htmlreport.parser.ToJunitXmlBase` | دالة |
| `جونيت_2_هتملريبورت_بارسير_إلى_جونيت_كسمل_أساس_توجونيت` | `junit2htmlreport.parser.ToJunitXmlBase.tojunit` | دالة |
| `جونيت_2_هتملريبورت_بارسير_إلى_جونيت_كسمل_أساس_ماك_يليمينت` | `junit2htmlreport.parser.ToJunitXmlBase.make_element` | دالة |
| `جونيت_2_هتملريبورت_بارسير_انتشور_أساس` | `junit2htmlreport.parser.AnchorBase` | دالة |
| `جونيت_2_هتملريبورت_بارسير_انتشور_أساس_انتشور` | `junit2htmlreport.parser.AnchorBase.anchor` | دالة |
| `جونيت_2_هتملريبورت_بارسير_انتشور_أساس_يد` | `junit2htmlreport.parser.AnchorBase.id` | دالة |
| `جونيت_2_هتملريبورت_بارسير_بارسير_خطأ` | `junit2htmlreport.parser.ParserError` | دالة |
| `جونيت_2_هتملريبورت_بارسير_بروبيرتي` | `junit2htmlreport.parser.Property` | دالة |
| `جونيت_2_هتملريبورت_بارسير_بروبيرتي_توجونيت` | `junit2htmlreport.parser.Property.tojunit` | دالة |
| `جونيت_2_هتملريبورت_بارسير_جونيت` | `junit2htmlreport.parser.Junit` | دالة |
| `جونيت_2_هتملريبورت_بارسير_جونيت_بروسيس` | `junit2htmlreport.parser.Junit.process` | دالة |
| `جونيت_2_هتملريبورت_بارسير_جونيت_هتمل` | `junit2htmlreport.parser.Junit.html` | دالة |
| `جونيت_2_هتملريبورت_بارسير_سويت` | `junit2htmlreport.parser.Suite` | دالة |
| `جونيت_2_هتملريبورت_بارسير_سويت_باسيد` | `junit2htmlreport.parser.Suite.passed` | دالة |
| `جونيت_2_هتملريبورت_بارسير_سويت_توجونيت` | `junit2htmlreport.parser.Suite.tojunit` | دالة |
| `جونيت_2_هتملريبورت_بارسير_سويت_سكيبيد` | `junit2htmlreport.parser.Suite.skipped` | دالة |
| `جونيت_2_هتملريبورت_بارسير_سويت_فيليد` | `junit2htmlreport.parser.Suite.failed` | دالة |
| `جونيت_2_هتملريبورت_بارسير_سويت_كل` | `junit2htmlreport.parser.Suite.all` | دالة |
| `جونيت_2_هتملريبورت_بارسير_كاس` | `junit2htmlreport.parser.Case` | دالة |
| `جونيت_2_هتملريبورت_بارسير_كاس_اوتكوم` | `junit2htmlreport.parser.Case.outcome` | دالة |
| `جونيت_2_هتملريبورت_بارسير_كاس_باسينام` | `junit2htmlreport.parser.Case.basename` | دالة |
| `جونيت_2_هتملريبورت_بارسير_كاس_بريفيكس` | `junit2htmlreport.parser.Case.prefix` | دالة |
| `جونيت_2_هتملريبورت_بارسير_كاس_توجونيت` | `junit2htmlreport.parser.Case.tojunit` | دالة |
| `جونيت_2_هتملريبورت_بارسير_كاس_فولنام` | `junit2htmlreport.parser.Case.fullname` | دالة |
| `جونيت_2_هتملريبورت_بارسير_كاس_فيليد` | `junit2htmlreport.parser.Case.failed` | دالة |
| `جونيت_2_هتملريبورت_بارسير_كلاس` | `junit2htmlreport.parser.Class` | دالة |
| `جونيت_2_هتملريبورت_بارسير_كلين_كسمل_اتريبوت` | `junit2htmlreport.parser.clean_xml_attribute` | دالة |
| `جونيت_2_هتملريبورت_بارسيريمبل_حمّل_ريبورت` | `junit2htmlreport.parserimpl.load_report` | دالة |
| `جونيت_2_هتملريبورت_بارسيريمبل_حمّل_نص` | `junit2htmlreport.parserimpl.load_string` | دالة |
| `جونيت_2_هتملريبورت_تيكستوتيلس_ونيكود_نص` | `junit2htmlreport.textutils.unicode_str` | دالة |
| `جونيت_2_هتملريبورت_رونير_بدء` | `junit2htmlreport.runner.start` | دالة |
| `جونيت_2_هتملريبورت_رونير_شغّل` | `junit2htmlreport.runner.run` | دالة |
| `جونيت_2_هتملريبورت_ريندير_HTML_ريبورت` | `junit2htmlreport.render.HTMLReport` | دالة |
| `جونيت_2_هتملريبورت_ريندير_HTML_ريبورت_حمّل` | `junit2htmlreport.render.HTMLReport.load` | دالة |
| `جونيت_2_هتملريبورت_ريندير_جونيت_لودير_أساس` | `junit2htmlreport.render.JunitLoaderBase` | دالة |
| `جونيت_2_هتملريبورت_ريندير_ريبورت_كونتينير` | `junit2htmlreport.render.ReportContainer` | دالة |
| `جونيت_2_هتملريبورت_ريندير_ريبورت_كونتينير_أضف_ريبورت` | `junit2htmlreport.render.ReportContainer.add_report` | دالة |
| `جونيت_2_هتملريبورت_ريندير_ريبورت_كونتينير_سكيبس` | `junit2htmlreport.render.ReportContainer.skips` | دالة |
| `جونيت_2_هتملريبورت_ريندير_ريبورت_كونتينير_فيلوريس` | `junit2htmlreport.render.ReportContainer.failures` | دالة |
| `جونيت_2_هتملريبورت_ريندير_لودير_فاكتوري` | `junit2htmlreport.render.LoaderFactory` | دالة |
| `جونيت_2_هتملريبورت_ريندير_لودير_فاكتوري_أضف_فيليسيستيم_لودير` | `junit2htmlreport.render.LoaderFactory.add_filesystem_loader` | دالة |
| `جونيت_2_هتملريبورت_ريندير_لودير_فاكتوري_جلب_لودير` | `junit2htmlreport.render.LoaderFactory.get_loader` | دالة |
| `جونيت_2_هتملريبورت_ريندير_لودير_فاكتوري_سيليكت_لودير` | `junit2htmlreport.render.LoaderFactory.select_loader` | دالة |
| `جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة` | `junit2htmlreport.case_result.CaseResult` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_HTML_ماتريكس` | `junit2htmlreport.matrix.HTMLMatrix` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس` | `junit2htmlreport.matrix.ReportMatrix` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_أضف_ريبورت` | `junit2htmlreport.matrix.ReportMatrix.add_report` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_أضف_كاس_نتيجة` | `junit2htmlreport.matrix.ReportMatrix.add_case_result` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_ريبورت_وردير` | `junit2htmlreport.matrix.ReportMatrix.report_order` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_سوماري` | `junit2htmlreport.matrix.ReportMatrix.summary` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_شورت_اوتكوم` | `junit2htmlreport.matrix.ReportMatrix.short_outcome` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_كلاس_وقت_بريكدون` | `junit2htmlreport.matrix.ReportMatrix.class_time_breakdown` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_كومبينيد_نتيجة` | `junit2htmlreport.matrix.ReportMatrix.combined_result` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_كومبينيد_نتيجة_قائمة` | `junit2htmlreport.matrix.ReportMatrix.combined_result_list` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_نص_ريبورت_ماتريكس` | `junit2htmlreport.matrix.TextReportMatrix` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_نص_ريبورت_ماتريكس_سوماري` | `junit2htmlreport.matrix.TextReportMatrix.summary` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_هتمل_ريبورت_ماتريكس` | `junit2htmlreport.matrix.HtmlReportMatrix` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_هتمل_ريبورت_ماتريكس_أضف_ريبورت` | `junit2htmlreport.matrix.HtmlReportMatrix.add_report` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_هتمل_ريبورت_ماتريكس_سوماري` | `junit2htmlreport.matrix.HtmlReportMatrix.summary` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_هتمل_ريبورت_ماتريكس_شورت_اكسيس` | `junit2htmlreport.matrix.HtmlReportMatrix.short_axis` | دالة |
| `جونيت_2_هتملريبورت_ماتريكس_هتمل_ريبورت_ماتريكس_شورت_اوتكوم` | `junit2htmlreport.matrix.HtmlReportMatrix.short_outcome` | دالة |
| `جونيت_2_هتملريبورت_ميرج_ميرجير` | `junit2htmlreport.merge.Merger` | دالة |
| `جونيت_2_هتملريبورت_ميرج_ميرجير_أضف_ريبورت` | `junit2htmlreport.merge.Merger.add_report` | دالة |
| `جونيت_2_هتملريبورت_ميرج_ميرجير_أضف_سويت` | `junit2htmlreport.merge.Merger.add_suite` | دالة |
| `جونيت_2_هتملريبورت_ميرج_ميرجير_توجونيت` | `junit2htmlreport.merge.Merger.tojunit` | دالة |
| `جونيت_2_هتملريبورت_ميرج_ميرجير_توكسملسترينج` | `junit2htmlreport.merge.Merger.toxmlstring` | دالة |
| `جونيت_2_هتملريبورت_ميرج_ميرجير_كالكولات_دوراتيون` | `junit2htmlreport.merge.Merger.calculate_duration` | دالة |
| `جونيت_2_هتملريبورت_ميرج_هل_جونيت_ملف` | `junit2htmlreport.merge.is_junit_file` | دالة |
| `جونيت_2_هتملريبورت_بارسير_NO_كلاسنام` | `junit2htmlreport.parser.NO_CLASSNAME` | ثابت |
| `جونيت_2_هتملريبورت_بارسير_TYPE_تشيكينج` | `junit2htmlreport.parser.TYPE_CHECKING` | ثابت |
| `جونيت_2_هتملريبورت_بارسير_ابسينت` | `junit2htmlreport.parser.ABSENT` | ثابت |
| `جونيت_2_هتملريبورت_بارسير_باسيد` | `junit2htmlreport.parser.PASSED` | ثابت |
| `جونيت_2_هتملريبورت_بارسير_سكيبيد` | `junit2htmlreport.parser.SKIPPED` | ثابت |
| `جونيت_2_هتملريبورت_بارسير_فيليد` | `junit2htmlreport.parser.FAILED` | ثابت |
| `جونيت_2_هتملريبورت_بارسير_ونكنون` | `junit2htmlreport.parser.UNKNOWN` | ثابت |
| `جونيت_2_هتملريبورت_رونير_TYPE_تشيكينج` | `junit2htmlreport.runner.TYPE_CHECKING` | ثابت |
| `جونيت_2_هتملريبورت_ريندير_TYPE_تشيكينج` | `junit2htmlreport.render.TYPE_CHECKING` | ثابت |
| `جونيت_2_هتملريبورت_ريندير_لودير_فاكتوري_THEME_DIR_ENV` | `junit2htmlreport.render.LoaderFactory.THEME_DIR_ENV` | ثابت |
| `جونيت_2_هتملريبورت_ريندير_لودير_فاكتوري_افتراضي` | `junit2htmlreport.render.LoaderFactory.DEFAULT` | ثابت |
| `جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_TOTAL_FAIL` | `junit2htmlreport.case_result.CaseResult.TOTAL_FAIL` | ثابت |
| `جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_ابسينت` | `junit2htmlreport.case_result.CaseResult.ABSENT` | ثابت |
| `جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_بارتيال_FAIL` | `junit2htmlreport.case_result.CaseResult.PARTIAL_FAIL` | ثابت |
| `جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_بارتيال_PASS` | `junit2htmlreport.case_result.CaseResult.PARTIAL_PASS` | ثابت |
| `جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_باسيد` | `junit2htmlreport.case_result.CaseResult.PASSED` | ثابت |
| `جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_سكيبيد` | `junit2htmlreport.case_result.CaseResult.SKIPPED` | ثابت |
| `جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_فيليد` | `junit2htmlreport.case_result.CaseResult.FAILED` | ثابت |
| `جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_ونتيستيد` | `junit2htmlreport.case_result.CaseResult.UNTESTED` | ثابت |
| `جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_ونكنون` | `junit2htmlreport.case_result.CaseResult.UNKNOWN` | ثابت |
| `جونيت_2_هتملريبورت_ماتريكس_TOTAL_FAIL` | `junit2htmlreport.matrix.TOTAL_FAIL` | ثابت |
| `جونيت_2_هتملريبورت_ماتريكس_TYPE_تشيكينج` | `junit2htmlreport.matrix.TYPE_CHECKING` | ثابت |
| `جونيت_2_هتملريبورت_ماتريكس_بارتيال_FAIL` | `junit2htmlreport.matrix.PARTIAL_FAIL` | ثابت |
| `جونيت_2_هتملريبورت_ماتريكس_بارتيال_PASS` | `junit2htmlreport.matrix.PARTIAL_PASS` | ثابت |
| `جونيت_2_هتملريبورت_ماتريكس_ونتيستيد` | `junit2htmlreport.matrix.UNTESTED` | ثابت |
| `جونيت_2_هتملريبورت_ميرج_TYPE_تشيكينج` | `junit2htmlreport.merge.TYPE_CHECKING` | ثابت |

"""مولّد تلقائياً — مكتبة junit2html لـ APL.

مكتبة junit2htmlreport للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية junit2htmlreport، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUNIT2HTML_FUNCS = {
    "جونيت_2_هتملريبورت_بارسير_إلى_جونيت_كسمل_أساس": "junit2htmlreport.parser.ToJunitXmlBase",
    "جونيت_2_هتملريبورت_بارسير_إلى_جونيت_كسمل_أساس_توجونيت": "junit2htmlreport.parser.ToJunitXmlBase.tojunit",
    "جونيت_2_هتملريبورت_بارسير_إلى_جونيت_كسمل_أساس_ماك_يليمينت": "junit2htmlreport.parser.ToJunitXmlBase.make_element",
    "جونيت_2_هتملريبورت_بارسير_انتشور_أساس": "junit2htmlreport.parser.AnchorBase",
    "جونيت_2_هتملريبورت_بارسير_انتشور_أساس_انتشور": "junit2htmlreport.parser.AnchorBase.anchor",
    "جونيت_2_هتملريبورت_بارسير_انتشور_أساس_يد": "junit2htmlreport.parser.AnchorBase.id",
    "جونيت_2_هتملريبورت_بارسير_بارسير_خطأ": "junit2htmlreport.parser.ParserError",
    "جونيت_2_هتملريبورت_بارسير_بروبيرتي": "junit2htmlreport.parser.Property",
    "جونيت_2_هتملريبورت_بارسير_بروبيرتي_توجونيت": "junit2htmlreport.parser.Property.tojunit",
    "جونيت_2_هتملريبورت_بارسير_جونيت": "junit2htmlreport.parser.Junit",
    "جونيت_2_هتملريبورت_بارسير_جونيت_بروسيس": "junit2htmlreport.parser.Junit.process",
    "جونيت_2_هتملريبورت_بارسير_جونيت_هتمل": "junit2htmlreport.parser.Junit.html",
    "جونيت_2_هتملريبورت_بارسير_سويت": "junit2htmlreport.parser.Suite",
    "جونيت_2_هتملريبورت_بارسير_سويت_باسيد": "junit2htmlreport.parser.Suite.passed",
    "جونيت_2_هتملريبورت_بارسير_سويت_توجونيت": "junit2htmlreport.parser.Suite.tojunit",
    "جونيت_2_هتملريبورت_بارسير_سويت_سكيبيد": "junit2htmlreport.parser.Suite.skipped",
    "جونيت_2_هتملريبورت_بارسير_سويت_فيليد": "junit2htmlreport.parser.Suite.failed",
    "جونيت_2_هتملريبورت_بارسير_سويت_كل": "junit2htmlreport.parser.Suite.all",
    "جونيت_2_هتملريبورت_بارسير_كاس": "junit2htmlreport.parser.Case",
    "جونيت_2_هتملريبورت_بارسير_كاس_اوتكوم": "junit2htmlreport.parser.Case.outcome",
    "جونيت_2_هتملريبورت_بارسير_كاس_باسينام": "junit2htmlreport.parser.Case.basename",
    "جونيت_2_هتملريبورت_بارسير_كاس_بريفيكس": "junit2htmlreport.parser.Case.prefix",
    "جونيت_2_هتملريبورت_بارسير_كاس_توجونيت": "junit2htmlreport.parser.Case.tojunit",
    "جونيت_2_هتملريبورت_بارسير_كاس_فولنام": "junit2htmlreport.parser.Case.fullname",
    "جونيت_2_هتملريبورت_بارسير_كاس_فيليد": "junit2htmlreport.parser.Case.failed",
    "جونيت_2_هتملريبورت_بارسير_كلاس": "junit2htmlreport.parser.Class",
    "جونيت_2_هتملريبورت_بارسير_كلين_كسمل_اتريبوت": "junit2htmlreport.parser.clean_xml_attribute",
    "جونيت_2_هتملريبورت_بارسيريمبل_حمّل_ريبورت": "junit2htmlreport.parserimpl.load_report",
    "جونيت_2_هتملريبورت_بارسيريمبل_حمّل_نص": "junit2htmlreport.parserimpl.load_string",
    "جونيت_2_هتملريبورت_تيكستوتيلس_ونيكود_نص": "junit2htmlreport.textutils.unicode_str",
    "جونيت_2_هتملريبورت_رونير_بدء": "junit2htmlreport.runner.start",
    "جونيت_2_هتملريبورت_رونير_شغّل": "junit2htmlreport.runner.run",
    "جونيت_2_هتملريبورت_ريندير_HTML_ريبورت": "junit2htmlreport.render.HTMLReport",
    "جونيت_2_هتملريبورت_ريندير_HTML_ريبورت_حمّل": "junit2htmlreport.render.HTMLReport.load",
    "جونيت_2_هتملريبورت_ريندير_جونيت_لودير_أساس": "junit2htmlreport.render.JunitLoaderBase",
    "جونيت_2_هتملريبورت_ريندير_ريبورت_كونتينير": "junit2htmlreport.render.ReportContainer",
    "جونيت_2_هتملريبورت_ريندير_ريبورت_كونتينير_أضف_ريبورت": "junit2htmlreport.render.ReportContainer.add_report",
    "جونيت_2_هتملريبورت_ريندير_ريبورت_كونتينير_سكيبس": "junit2htmlreport.render.ReportContainer.skips",
    "جونيت_2_هتملريبورت_ريندير_ريبورت_كونتينير_فيلوريس": "junit2htmlreport.render.ReportContainer.failures",
    "جونيت_2_هتملريبورت_ريندير_لودير_فاكتوري": "junit2htmlreport.render.LoaderFactory",
    "جونيت_2_هتملريبورت_ريندير_لودير_فاكتوري_أضف_فيليسيستيم_لودير": "junit2htmlreport.render.LoaderFactory.add_filesystem_loader",
    "جونيت_2_هتملريبورت_ريندير_لودير_فاكتوري_جلب_لودير": "junit2htmlreport.render.LoaderFactory.get_loader",
    "جونيت_2_هتملريبورت_ريندير_لودير_فاكتوري_سيليكت_لودير": "junit2htmlreport.render.LoaderFactory.select_loader",
    "جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة": "junit2htmlreport.case_result.CaseResult",
    "جونيت_2_هتملريبورت_ماتريكس_HTML_ماتريكس": "junit2htmlreport.matrix.HTMLMatrix",
    "جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس": "junit2htmlreport.matrix.ReportMatrix",
    "جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_أضف_ريبورت": "junit2htmlreport.matrix.ReportMatrix.add_report",
    "جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_أضف_كاس_نتيجة": "junit2htmlreport.matrix.ReportMatrix.add_case_result",
    "جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_ريبورت_وردير": "junit2htmlreport.matrix.ReportMatrix.report_order",
    "جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_سوماري": "junit2htmlreport.matrix.ReportMatrix.summary",
    "جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_شورت_اوتكوم": "junit2htmlreport.matrix.ReportMatrix.short_outcome",
    "جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_كلاس_وقت_بريكدون": "junit2htmlreport.matrix.ReportMatrix.class_time_breakdown",
    "جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_كومبينيد_نتيجة": "junit2htmlreport.matrix.ReportMatrix.combined_result",
    "جونيت_2_هتملريبورت_ماتريكس_ريبورت_ماتريكس_كومبينيد_نتيجة_قائمة": "junit2htmlreport.matrix.ReportMatrix.combined_result_list",
    "جونيت_2_هتملريبورت_ماتريكس_نص_ريبورت_ماتريكس": "junit2htmlreport.matrix.TextReportMatrix",
    "جونيت_2_هتملريبورت_ماتريكس_نص_ريبورت_ماتريكس_سوماري": "junit2htmlreport.matrix.TextReportMatrix.summary",
    "جونيت_2_هتملريبورت_ماتريكس_هتمل_ريبورت_ماتريكس": "junit2htmlreport.matrix.HtmlReportMatrix",
    "جونيت_2_هتملريبورت_ماتريكس_هتمل_ريبورت_ماتريكس_أضف_ريبورت": "junit2htmlreport.matrix.HtmlReportMatrix.add_report",
    "جونيت_2_هتملريبورت_ماتريكس_هتمل_ريبورت_ماتريكس_سوماري": "junit2htmlreport.matrix.HtmlReportMatrix.summary",
    "جونيت_2_هتملريبورت_ماتريكس_هتمل_ريبورت_ماتريكس_شورت_اكسيس": "junit2htmlreport.matrix.HtmlReportMatrix.short_axis",
    "جونيت_2_هتملريبورت_ماتريكس_هتمل_ريبورت_ماتريكس_شورت_اوتكوم": "junit2htmlreport.matrix.HtmlReportMatrix.short_outcome",
    "جونيت_2_هتملريبورت_ميرج_ميرجير": "junit2htmlreport.merge.Merger",
    "جونيت_2_هتملريبورت_ميرج_ميرجير_أضف_ريبورت": "junit2htmlreport.merge.Merger.add_report",
    "جونيت_2_هتملريبورت_ميرج_ميرجير_أضف_سويت": "junit2htmlreport.merge.Merger.add_suite",
    "جونيت_2_هتملريبورت_ميرج_ميرجير_توجونيت": "junit2htmlreport.merge.Merger.tojunit",
    "جونيت_2_هتملريبورت_ميرج_ميرجير_توكسملسترينج": "junit2htmlreport.merge.Merger.toxmlstring",
    "جونيت_2_هتملريبورت_ميرج_ميرجير_كالكولات_دوراتيون": "junit2htmlreport.merge.Merger.calculate_duration",
    "جونيت_2_هتملريبورت_ميرج_هل_جونيت_ملف": "junit2htmlreport.merge.is_junit_file",
}

JUNIT2HTML_CONSTS = {
    "جونيت_2_هتملريبورت_بارسير_NO_كلاسنام": "junit2htmlreport.parser.NO_CLASSNAME",
    "جونيت_2_هتملريبورت_بارسير_TYPE_تشيكينج": "junit2htmlreport.parser.TYPE_CHECKING",
    "جونيت_2_هتملريبورت_بارسير_ابسينت": "junit2htmlreport.parser.ABSENT",
    "جونيت_2_هتملريبورت_بارسير_باسيد": "junit2htmlreport.parser.PASSED",
    "جونيت_2_هتملريبورت_بارسير_سكيبيد": "junit2htmlreport.parser.SKIPPED",
    "جونيت_2_هتملريبورت_بارسير_فيليد": "junit2htmlreport.parser.FAILED",
    "جونيت_2_هتملريبورت_بارسير_ونكنون": "junit2htmlreport.parser.UNKNOWN",
    "جونيت_2_هتملريبورت_رونير_TYPE_تشيكينج": "junit2htmlreport.runner.TYPE_CHECKING",
    "جونيت_2_هتملريبورت_ريندير_TYPE_تشيكينج": "junit2htmlreport.render.TYPE_CHECKING",
    "جونيت_2_هتملريبورت_ريندير_لودير_فاكتوري_THEME_DIR_ENV": "junit2htmlreport.render.LoaderFactory.THEME_DIR_ENV",
    "جونيت_2_هتملريبورت_ريندير_لودير_فاكتوري_افتراضي": "junit2htmlreport.render.LoaderFactory.DEFAULT",
    "جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_TOTAL_FAIL": "junit2htmlreport.case_result.CaseResult.TOTAL_FAIL",
    "جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_ابسينت": "junit2htmlreport.case_result.CaseResult.ABSENT",
    "جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_بارتيال_FAIL": "junit2htmlreport.case_result.CaseResult.PARTIAL_FAIL",
    "جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_بارتيال_PASS": "junit2htmlreport.case_result.CaseResult.PARTIAL_PASS",
    "جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_باسيد": "junit2htmlreport.case_result.CaseResult.PASSED",
    "جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_سكيبيد": "junit2htmlreport.case_result.CaseResult.SKIPPED",
    "جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_فيليد": "junit2htmlreport.case_result.CaseResult.FAILED",
    "جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_ونتيستيد": "junit2htmlreport.case_result.CaseResult.UNTESTED",
    "جونيت_2_هتملريبورت_كاس_نتيجة_كاس_نتيجة_ونكنون": "junit2htmlreport.case_result.CaseResult.UNKNOWN",
    "جونيت_2_هتملريبورت_ماتريكس_TOTAL_FAIL": "junit2htmlreport.matrix.TOTAL_FAIL",
    "جونيت_2_هتملريبورت_ماتريكس_TYPE_تشيكينج": "junit2htmlreport.matrix.TYPE_CHECKING",
    "جونيت_2_هتملريبورت_ماتريكس_بارتيال_FAIL": "junit2htmlreport.matrix.PARTIAL_FAIL",
    "جونيت_2_هتملريبورت_ماتريكس_بارتيال_PASS": "junit2htmlreport.matrix.PARTIAL_PASS",
    "جونيت_2_هتملريبورت_ماتريكس_ونتيستيد": "junit2htmlreport.matrix.UNTESTED",
    "جونيت_2_هتملريبورت_ميرج_TYPE_تشيكينج": "junit2htmlreport.merge.TYPE_CHECKING",
}

IMPORT_MODULES = ['junit2htmlreport', 'junit2htmlreport.case_result', 'junit2htmlreport.matrix', 'junit2htmlreport.merge', 'junit2htmlreport.parser', 'junit2htmlreport.parserimpl', 'junit2htmlreport.render', 'junit2htmlreport.runner', 'junit2htmlreport.textutils']
IMPORT_CHECK = r"(?<![\w.])(?:junit2htmlreport)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUNIT2HTML_HELP = [
    "# junit2html - مكتبة junit2htmlreport للغة APL",
]

_JUNIT2HTML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _junit2html_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUNIT2HTML_CONSTS:
        return JUNIT2HTML_CONSTS[word]
    if word in JUNIT2HTML_FUNCS:
        return JUNIT2HTML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUNIT2HTML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUNIT2HTML_TOKEN.sub(_junit2html_replace, text)

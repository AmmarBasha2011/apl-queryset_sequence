"""مولّد تلقائياً — مكتبة queryset_sequence لـ APL.

مكتبة queryset_sequence للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية queryset_sequence، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QUERYSET_SEQUENCE_FUNCS = {
    "كويريسيت_تسلسل_أساس_يتيرابل": "queryset_sequence.BaseIterable",
    "كويريسيت_تسلسل_بروكسي_موديل": "queryset_sequence.ProxyModel",
    "كويريسيت_تسلسل_فلات_قيم_قائمة_يتيرابل": "queryset_sequence.FlatValuesListIterable",
    "كويريسيت_تسلسل_قيم_قائمة_يتيرابل": "queryset_sequence.ValuesListIterable",
    "كويريسيت_تسلسل_قيم_يتيرابل": "queryset_sequence.ValuesIterable",
    "كويريسيت_تسلسل_كمب": "queryset_sequence.cmp",
    "كويريسيت_تسلسل_كومسوم": "queryset_sequence.cumsum",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل": "queryset_sequence.QuerySetSequence",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_آخر": "queryset_sequence.QuerySetSequence.last",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_أول": "queryset_sequence.QuerySetSequence.first",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_إنشاء": "queryset_sequence.QuerySetSequence.create",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_ابولك_إنشاء": "queryset_sequence.QuerySetSequence.abulk_create",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_ابولك_حدّث": "queryset_sequence.QuerySetSequence.abulk_update",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_اتحاد": "queryset_sequence.QuerySetSequence.union",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_اجريجات": "queryset_sequence.QuerySetSequence.aaggregate",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_اجريجات_2": "queryset_sequence.QuerySetSequence.aggregate",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_اجيت": "queryset_sequence.QuerySetSequence.aget",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_اجيت_ور_إنشاء": "queryset_sequence.QuerySetSequence.aget_or_create",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_احذف": "queryset_sequence.QuerySetSequence.delete",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_اديليت": "queryset_sequence.QuerySetSequence.adelete",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_اس_ماناجير": "queryset_sequence.QuerySetSequence.as_manager",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_استثناء": "queryset_sequence.QuerySetSequence.exclude",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_اعكس": "queryset_sequence.QuerySetSequence.reverse",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_افيرست": "queryset_sequence.QuerySetSequence.afirst",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_اكاونت": "queryset_sequence.QuerySetSequence.acount",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_اكريت": "queryset_sequence.QuerySetSequence.acreate",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_اكونتينس": "queryset_sequence.QuerySetSequence.acontains",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_الاتيست": "queryset_sequence.QuerySetSequence.alatest",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_الاست": "queryset_sequence.QuerySetSequence.alast",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_الياس": "queryset_sequence.QuerySetSequence.alias",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_انوتات": "queryset_sequence.QuerySetSequence.annotate",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_اوبدات": "queryset_sequence.QuerySetSequence.aupdate",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_اوبدات_ور_إنشاء": "queryset_sequence.QuerySetSequence.aupdate_or_create",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_ايرليست": "queryset_sequence.QuerySetSequence.aearliest",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_ايكسبلين": "queryset_sequence.QuerySetSequence.aexplain",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_ايكسيستس": "queryset_sequence.QuerySetSequence.aexists",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_بريفيتش_ريلاتيد": "queryset_sequence.QuerySetSequence.prefetch_related",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_بولك_إنشاء": "queryset_sequence.QuerySetSequence.bulk_create",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_بولك_حدّث": "queryset_sequence.QuerySetSequence.bulk_update",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_تقاطع": "queryset_sequence.QuerySetSequence.intersection",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_جلب": "queryset_sequence.QuerySetSequence.get",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_جلب_كويريسيتس": "queryset_sequence.QuerySetSequence.get_querysets",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_جلب_ور_إنشاء": "queryset_sequence.QuerySetSequence.get_or_create",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_حدّث": "queryset_sequence.QuerySetSequence.update",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_حدّث_ور_إنشاء": "queryset_sequence.QuerySetSequence.update_or_create",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_داتيتيميس": "queryset_sequence.QuerySetSequence.datetimes",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_داتيس": "queryset_sequence.QuerySetSequence.dates",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_ديفير": "queryset_sequence.QuerySetSequence.defer",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_راو": "queryset_sequence.QuerySetSequence.raw",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_سيليكت_ريلاتيد": "queryset_sequence.QuerySetSequence.select_related",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_سيليكت_فور_حدّث": "queryset_sequence.QuerySetSequence.select_for_update",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_صفّي": "queryset_sequence.QuerySetSequence.filter",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_عدد": "queryset_sequence.QuerySetSequence.count",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_فرق": "queryset_sequence.QuerySetSequence.difference",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_فقط": "queryset_sequence.QuerySetSequence.only",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_قيم": "queryset_sequence.QuerySetSequence.values",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_قيم_قائمة": "queryset_sequence.QuerySetSequence.values_list",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_كل": "queryset_sequence.QuerySetSequence.all",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_لاتيست": "queryset_sequence.QuerySetSequence.latest",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_لاشيء": "queryset_sequence.QuerySetSequence.none",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_مكرر": "queryset_sequence.QuerySetSequence.iterator",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_مميز": "queryset_sequence.QuerySetSequence.distinct",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_وردير_حسب": "queryset_sequence.QuerySetSequence.order_by",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_وسينج": "queryset_sequence.QuerySetSequence.using",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_يتيراتور": "queryset_sequence.QuerySetSequence.aiterator",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_يحتوي": "queryset_sequence.QuerySetSequence.contains",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_يرليست": "queryset_sequence.QuerySetSequence.earliest",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_يكسبلين": "queryset_sequence.QuerySetSequence.explain",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_يكسترا": "queryset_sequence.QuerySetSequence.extra",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_يكسيستس": "queryset_sequence.QuerySetSequence.exists",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_ين_بولك": "queryset_sequence.QuerySetSequence.ain_bulk",
    "كويريسيت_تسلسل_كويري_ضبط_تسلسل_ين_بولك_2": "queryset_sequence.QuerySetSequence.in_bulk",
    "كويريسيت_تسلسل_موديل_يتيرابل": "queryset_sequence.ModelIterable",
    "كويريسيت_تسلسل_مولتيبلي_يتيرابليس": "queryset_sequence.multiply_iterables",
    "كويريسيت_تسلسل_ناميد_قيم_قائمة_يتيرابل": "queryset_sequence.NamedValuesListIterable",
}

QUERYSET_SEQUENCE_CONSTS = {
    "كويريسيت_تسلسل_لوكوب_SEP": "queryset_sequence.LOOKUP_SEP",
}

IMPORT_MODULES = ['queryset_sequence']
IMPORT_CHECK = r"(?<![\w.])(?:queryset_sequence)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QUERYSET_SEQUENCE_HELP = [
    "# queryset_sequence - مكتبة queryset_sequence للغة APL",
]

_QUERYSET_SEQUENCE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _queryset_sequence_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QUERYSET_SEQUENCE_CONSTS:
        return QUERYSET_SEQUENCE_CONSTS[word]
    if word in QUERYSET_SEQUENCE_FUNCS:
        return QUERYSET_SEQUENCE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QUERYSET_SEQUENCE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QUERYSET_SEQUENCE_TOKEN.sub(_queryset_sequence_replace, text)

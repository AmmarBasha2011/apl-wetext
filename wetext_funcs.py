"""مولّد تلقائياً — مكتبة wetext لـ APL.

مكتبة wetext للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wetext، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WETEXT_FUNCS = {
    "ويتيكست_إعداد_نورماليزير_إعداد": "wetext.config.NormalizerConfig",
    "ويتيكست_اليجنمينت_اليجنمينت_خطأ": "wetext.alignment.AlignmentError",
    "ويتيكست_اليجنمينت_نورماليزاتيون_كانديدات": "wetext.alignment.NormalizationCandidate",
    "ويتيكست_اليجنمينت_نورماليزاتيون_كانديدات_اس_قاموس": "wetext.alignment.NormalizationCandidate.as_dict",
    "ويتيكست_اليجنمينت_نورماليزاتيون_مابينج": "wetext.alignment.NormalizationMapping",
    "ويتيكست_اليجنمينت_نورماليزاتيون_مابينج_اس_قاموس": "wetext.alignment.NormalizationMapping.as_dict",
    "ويتيكست_اليجنمينت_نورماليزاتيون_نتيجة": "wetext.alignment.NormalizationResult",
    "ويتيكست_اليجنمينت_نورماليزاتيون_نتيجة_اس_قاموس": "wetext.alignment.NormalizationResult.as_dict",
    "ويتيكست_تدفق_تدفق_نورماليزير": "wetext.stream.StreamNormalizer",
    "ويتيكست_تدفق_تدفق_نورماليزير_ريسيت": "wetext.stream.StreamNormalizer.reset",
    "ويتيكست_تدفق_تدفق_نورماليزير_فلوش": "wetext.stream.StreamNormalizer.flush",
    "ويتيكست_تدفق_تدفق_نورماليزير_فيد": "wetext.stream.StreamNormalizer.feed",
    "ويتيكست_توكين_بارسير_توكين": "wetext.token_parser.Token",
    "ويتيكست_توكين_بارسير_توكين_ألحق": "wetext.token_parser.Token.append",
    "ويتيكست_توكين_بارسير_توكين_بارس_خطأ": "wetext.token_parser.TokenParseError",
    "ويتيكست_توكين_بارسير_توكين_بارسير": "wetext.token_parser.TokenParser",
    "ويتيكست_توكين_بارسير_توكين_بارسير_اقرأ": "wetext.token_parser.TokenParser.read",
    "ويتيكست_توكين_بارسير_توكين_بارسير_بارس": "wetext.token_parser.TokenParser.parse",
    "ويتيكست_توكين_بارسير_توكين_بارسير_بارس_تشارس": "wetext.token_parser.TokenParser.parse_chars",
    "ويتيكست_توكين_بارسير_توكين_بارسير_بارس_حرف": "wetext.token_parser.TokenParser.parse_char",
    "ويتيكست_توكين_بارسير_توكين_بارسير_بارس_قيمة": "wetext.token_parser.TokenParser.parse_value",
    "ويتيكست_توكين_بارسير_توكين_بارسير_بارس_مفتاح": "wetext.token_parser.TokenParser.parse_key",
    "ويتيكست_توكين_بارسير_توكين_بارسير_بارس_وس": "wetext.token_parser.TokenParser.parse_ws",
    "ويتيكست_توكين_بارسير_توكين_بارسير_حمّل": "wetext.token_parser.TokenParser.load",
    "ويتيكست_توكين_بارسير_توكين_بارسير_ريوردير": "wetext.token_parser.TokenParser.reorder",
    "ويتيكست_توكين_بارسير_توكين_بارسير_ريوردير_ويث_سبانس": "wetext.token_parser.TokenParser.reorder_with_spans",
    "ويتيكست_توكين_بارسير_توكين_بارسير_يكسبيكت_تشارس": "wetext.token_parser.TokenParser.expect_chars",
    "ويتيكست_توكين_بارسير_توكين_نص": "wetext.token_parser.Token.string",
    "ويتيكست_توكين_بارسير_يسكاب_قيمة": "wetext.token_parser.escape_value",
    "ويتيكست_فست_وتيلس_اكسيبتور": "wetext.fst_utils.acceptor",
    "ويتيكست_فست_وتيلس_الأقصر_فريد_باثس": "wetext.fst_utils.shortest_unique_paths",
    "ويتيكست_فست_وتيلس_بروجيكت_اوتبوت": "wetext.fst_utils.project_output",
    "ويتيكست_فست_وتيلس_تراك_ينبوت_سبانس": "wetext.fst_utils.trace_input_spans",
    "ويتيكست_فست_وتيلس_ترانسدوك_ويث_سبانس": "wetext.fst_utils.transduce_with_spans",
    "ويتيكست_فست_وتيلس_فريد_اوتبوت_مسار_تدفق": "wetext.fst_utils.UniqueOutputPathStream",
    "ويتيكست_فست_وتيلس_فريد_اوتبوت_مسار_تدفق_اسحب": "wetext.fst_utils.UniqueOutputPathStream.pop",
    "ويتيكست_فست_وتيلس_فريد_اوتبوت_مسار_تدفق_اطّلع": "wetext.fst_utils.UniqueOutputPathStream.peek",
    "ويتيكست_فست_وتيلس_كومبوس_ينبوت": "wetext.fst_utils.compose_input",
    "ويتيكست_فست_وتيلس_كونسترين_اوتبوت": "wetext.fst_utils.constrain_output",
    "ويتيكست_فست_وتيلس_لينير_مسار": "wetext.fst_utils.linear_path",
    "ويتيكست_فست_وتيلس_ويغتيد_اوتبوت": "wetext.fst_utils.WeightedOutput",
    "ويتيكست_فست_وتيلس_يكساكت_مسار": "wetext.fst_utils.exact_path",
    "ويتيكست_كونستانتس_بروسيسور_مفتاح": "wetext.constants.processor_key",
    "ويتيكست_كونستانتس_فست_مسار": "wetext.constants.fst_path",
    "ويتيكست_لانجواجيس_فاليدات_بيبيلين": "wetext.languages.validate_pipeline",
    "ويتيكست_لانجواجيس_موديل_ناميس": "wetext.languages.model_names",
    "ويتيكست_وتيلس_بريبروسيس": "wetext.utils.preprocess",
    "ويتيكست_وتيلس_بوستبروسيس": "wetext.utils.postprocess",
    "ويتيكست_وتيلس_تاج": "wetext.utils.tag",
    "ويتيكست_وتيلس_جلب_لانج": "wetext.utils.get_lang",
    "ويتيكست_وتيلس_ريوردير": "wetext.utils.reorder",
    "ويتيكست_وتيلس_شاولد_نورماليز": "wetext.utils.should_normalize",
    "ويتيكست_وتيلس_فيرباليز": "wetext.utils.verbalize",
    "ويتيكست_وتيلس_نورماليز": "wetext.utils.normalize",
    "ويتيكست_وتيلس_نورماليز_كانديداتيس": "wetext.utils.normalize_candidates",
    "ويتيكست_وتيلس_نورماليز_ويث_مابينج": "wetext.utils.normalize_with_mapping",
    "ويتيكست_ويتيكست_نورماليزير": "wetext.wetext.Normalizer",
    "ويتيكست_ويتيكست_نورماليزير_نورماليز": "wetext.wetext.Normalizer.normalize",
    "ويتيكست_ويتيكست_نورماليزير_نورماليز_كانديداتيس": "wetext.wetext.Normalizer.normalize_candidates",
    "ويتيكست_ويتيكست_نورماليزير_نورماليز_ويث_مابينج": "wetext.wetext.Normalizer.normalize_with_mapping",
}

WETEXT_CONSTS = {
    "ويتيكست_توكين_بارسير_EOS": "wetext.token_parser.EOS",
    "ويتيكست_كونستانتس_EOS": "wetext.constants.EOS",
}

IMPORT_MODULES = ['wetext', 'wetext.alignment', 'wetext.config', 'wetext.constants', 'wetext.fst_utils', 'wetext.languages', 'wetext.stream', 'wetext.token_parser', 'wetext.utils', 'wetext.wetext']
IMPORT_CHECK = r"(?<![\w.])(?:wetext)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WETEXT_HELP = [
    "# wetext - مكتبة wetext للغة APL",
]

_WETEXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wetext_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WETEXT_CONSTS:
        return WETEXT_CONSTS[word]
    if word in WETEXT_FUNCS:
        return WETEXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WETEXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WETEXT_TOKEN.sub(_wetext_replace, text)

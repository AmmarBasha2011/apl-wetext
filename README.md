# مكتبة wetext للغة APL

مكتبة wetext للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `wetext`.

## التثبيت

```
عمار مكتبة تحميل wetext
```

أو من داخل مشروعك:

```apl
استورد wetext
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `wetext`، فلازم تكون متسطبة:

```
pip install wetext
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 60، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ويتيكست_إعداد_نورماليزير_إعداد` | `wetext.config.NormalizerConfig` | دالة |
| `ويتيكست_اليجنمينت_اليجنمينت_خطأ` | `wetext.alignment.AlignmentError` | دالة |
| `ويتيكست_اليجنمينت_نورماليزاتيون_كانديدات` | `wetext.alignment.NormalizationCandidate` | دالة |
| `ويتيكست_اليجنمينت_نورماليزاتيون_كانديدات_اس_قاموس` | `wetext.alignment.NormalizationCandidate.as_dict` | دالة |
| `ويتيكست_اليجنمينت_نورماليزاتيون_مابينج` | `wetext.alignment.NormalizationMapping` | دالة |
| `ويتيكست_اليجنمينت_نورماليزاتيون_مابينج_اس_قاموس` | `wetext.alignment.NormalizationMapping.as_dict` | دالة |
| `ويتيكست_اليجنمينت_نورماليزاتيون_نتيجة` | `wetext.alignment.NormalizationResult` | دالة |
| `ويتيكست_اليجنمينت_نورماليزاتيون_نتيجة_اس_قاموس` | `wetext.alignment.NormalizationResult.as_dict` | دالة |
| `ويتيكست_تدفق_تدفق_نورماليزير` | `wetext.stream.StreamNormalizer` | دالة |
| `ويتيكست_تدفق_تدفق_نورماليزير_ريسيت` | `wetext.stream.StreamNormalizer.reset` | دالة |
| `ويتيكست_تدفق_تدفق_نورماليزير_فلوش` | `wetext.stream.StreamNormalizer.flush` | دالة |
| `ويتيكست_تدفق_تدفق_نورماليزير_فيد` | `wetext.stream.StreamNormalizer.feed` | دالة |
| `ويتيكست_توكين_بارسير_توكين` | `wetext.token_parser.Token` | دالة |
| `ويتيكست_توكين_بارسير_توكين_ألحق` | `wetext.token_parser.Token.append` | دالة |
| `ويتيكست_توكين_بارسير_توكين_بارس_خطأ` | `wetext.token_parser.TokenParseError` | دالة |
| `ويتيكست_توكين_بارسير_توكين_بارسير` | `wetext.token_parser.TokenParser` | دالة |
| `ويتيكست_توكين_بارسير_توكين_بارسير_اقرأ` | `wetext.token_parser.TokenParser.read` | دالة |
| `ويتيكست_توكين_بارسير_توكين_بارسير_بارس` | `wetext.token_parser.TokenParser.parse` | دالة |
| `ويتيكست_توكين_بارسير_توكين_بارسير_بارس_تشارس` | `wetext.token_parser.TokenParser.parse_chars` | دالة |
| `ويتيكست_توكين_بارسير_توكين_بارسير_بارس_حرف` | `wetext.token_parser.TokenParser.parse_char` | دالة |
| `ويتيكست_توكين_بارسير_توكين_بارسير_بارس_قيمة` | `wetext.token_parser.TokenParser.parse_value` | دالة |
| `ويتيكست_توكين_بارسير_توكين_بارسير_بارس_مفتاح` | `wetext.token_parser.TokenParser.parse_key` | دالة |
| `ويتيكست_توكين_بارسير_توكين_بارسير_بارس_وس` | `wetext.token_parser.TokenParser.parse_ws` | دالة |
| `ويتيكست_توكين_بارسير_توكين_بارسير_حمّل` | `wetext.token_parser.TokenParser.load` | دالة |
| `ويتيكست_توكين_بارسير_توكين_بارسير_ريوردير` | `wetext.token_parser.TokenParser.reorder` | دالة |
| `ويتيكست_توكين_بارسير_توكين_بارسير_ريوردير_ويث_سبانس` | `wetext.token_parser.TokenParser.reorder_with_spans` | دالة |
| `ويتيكست_توكين_بارسير_توكين_بارسير_يكسبيكت_تشارس` | `wetext.token_parser.TokenParser.expect_chars` | دالة |
| `ويتيكست_توكين_بارسير_توكين_نص` | `wetext.token_parser.Token.string` | دالة |
| `ويتيكست_توكين_بارسير_يسكاب_قيمة` | `wetext.token_parser.escape_value` | دالة |
| `ويتيكست_فست_وتيلس_اكسيبتور` | `wetext.fst_utils.acceptor` | دالة |
| `ويتيكست_فست_وتيلس_الأقصر_فريد_باثس` | `wetext.fst_utils.shortest_unique_paths` | دالة |
| `ويتيكست_فست_وتيلس_بروجيكت_اوتبوت` | `wetext.fst_utils.project_output` | دالة |
| `ويتيكست_فست_وتيلس_تراك_ينبوت_سبانس` | `wetext.fst_utils.trace_input_spans` | دالة |
| `ويتيكست_فست_وتيلس_ترانسدوك_ويث_سبانس` | `wetext.fst_utils.transduce_with_spans` | دالة |
| `ويتيكست_فست_وتيلس_فريد_اوتبوت_مسار_تدفق` | `wetext.fst_utils.UniqueOutputPathStream` | دالة |
| `ويتيكست_فست_وتيلس_فريد_اوتبوت_مسار_تدفق_اسحب` | `wetext.fst_utils.UniqueOutputPathStream.pop` | دالة |
| `ويتيكست_فست_وتيلس_فريد_اوتبوت_مسار_تدفق_اطّلع` | `wetext.fst_utils.UniqueOutputPathStream.peek` | دالة |
| `ويتيكست_فست_وتيلس_كومبوس_ينبوت` | `wetext.fst_utils.compose_input` | دالة |
| `ويتيكست_فست_وتيلس_كونسترين_اوتبوت` | `wetext.fst_utils.constrain_output` | دالة |
| `ويتيكست_فست_وتيلس_لينير_مسار` | `wetext.fst_utils.linear_path` | دالة |
| `ويتيكست_فست_وتيلس_ويغتيد_اوتبوت` | `wetext.fst_utils.WeightedOutput` | دالة |
| `ويتيكست_فست_وتيلس_يكساكت_مسار` | `wetext.fst_utils.exact_path` | دالة |
| `ويتيكست_كونستانتس_بروسيسور_مفتاح` | `wetext.constants.processor_key` | دالة |
| `ويتيكست_كونستانتس_فست_مسار` | `wetext.constants.fst_path` | دالة |
| `ويتيكست_لانجواجيس_فاليدات_بيبيلين` | `wetext.languages.validate_pipeline` | دالة |
| `ويتيكست_لانجواجيس_موديل_ناميس` | `wetext.languages.model_names` | دالة |
| `ويتيكست_وتيلس_بريبروسيس` | `wetext.utils.preprocess` | دالة |
| `ويتيكست_وتيلس_بوستبروسيس` | `wetext.utils.postprocess` | دالة |
| `ويتيكست_وتيلس_تاج` | `wetext.utils.tag` | دالة |
| `ويتيكست_وتيلس_جلب_لانج` | `wetext.utils.get_lang` | دالة |
| `ويتيكست_وتيلس_ريوردير` | `wetext.utils.reorder` | دالة |
| `ويتيكست_وتيلس_شاولد_نورماليز` | `wetext.utils.should_normalize` | دالة |
| `ويتيكست_وتيلس_فيرباليز` | `wetext.utils.verbalize` | دالة |
| `ويتيكست_وتيلس_نورماليز` | `wetext.utils.normalize` | دالة |
| `ويتيكست_وتيلس_نورماليز_كانديداتيس` | `wetext.utils.normalize_candidates` | دالة |
| `ويتيكست_وتيلس_نورماليز_ويث_مابينج` | `wetext.utils.normalize_with_mapping` | دالة |
| `ويتيكست_ويتيكست_نورماليزير` | `wetext.wetext.Normalizer` | دالة |
| `ويتيكست_ويتيكست_نورماليزير_نورماليز` | `wetext.wetext.Normalizer.normalize` | دالة |
| `ويتيكست_ويتيكست_نورماليزير_نورماليز_كانديداتيس` | `wetext.wetext.Normalizer.normalize_candidates` | دالة |
| `ويتيكست_ويتيكست_نورماليزير_نورماليز_ويث_مابينج` | `wetext.wetext.Normalizer.normalize_with_mapping` | دالة |
| `ويتيكست_توكين_بارسير_EOS` | `wetext.token_parser.EOS` | ثابت |
| `ويتيكست_كونستانتس_EOS` | `wetext.constants.EOS` | ثابت |

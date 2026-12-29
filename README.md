Last updated: 2026-12-02

# مكتبة tiktoken للغة APL

عد الرموز لنماذج OpenAI. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tiktoken`.

## التثبيت

```
عمار مكتبة تحميل tiktoken
```

أو من داخل مشروعك:

```apl
استورد tiktoken
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tiktoken`، فلازم تكون متسطبة:

```
pip install tiktoken
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 29، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيك_توكن_حمّل_اقرأ_ملف` | `tiktoken.load.read_file` | دالة |
| `تيك_توكن_حمّل_اقرأ_ملف_مخزّن` | `tiktoken.load.read_file_cached` | دالة |
| `تيك_توكن_حمّل_بيانات_جيم_إلى_ميرجيبل_ب_رانكس` | `tiktoken.load.data_gym_to_mergeable_bpe_ranks` | دالة |
| `تيك_توكن_حمّل_تشيك_هاش` | `tiktoken.load.check_hash` | دالة |
| `تيك_توكن_حمّل_حمّل_تيكتوكين_ب` | `tiktoken.load.load_tiktoken_bpe` | دالة |
| `تيك_توكن_حمّل_فرّغ_تيكتوكين_ب` | `tiktoken.load.dump_tiktoken_bpe` | دالة |
| `تيك_توكن_ريجيستري_جلب_ينكودينج` | `tiktoken.registry.get_encoding` | دالة |
| `تيك_توكن_ريجيستري_قائمة_ينكودينج_ناميس` | `tiktoken.registry.list_encoding_names` | دالة |
| `تيك_توكن_كور_ريس_ديسالويد_سبيسيال_توكين` | `tiktoken.core.raise_disallowed_special_token` | دالة |
| `تيك_توكن_كور_ينكودينج` | `tiktoken.core.Encoding` | دالة |
| `تيك_توكن_كور_ينكودينج_توكين_بيت_قيم` | `tiktoken.core.Encoding.token_byte_values` | دالة |
| `تيك_توكن_كور_ينكودينج_ديكود` | `tiktoken.core.Encoding.decode` | دالة |
| `تيك_توكن_كور_ينكودينج_ديكود_باتش` | `tiktoken.core.Encoding.decode_batch` | دالة |
| `تيك_توكن_كور_ينكودينج_ديكود_بايتات` | `tiktoken.core.Encoding.decode_bytes` | دالة |
| `تيك_توكن_كور_ينكودينج_ديكود_بايتات_باتش` | `tiktoken.core.Encoding.decode_bytes_batch` | دالة |
| `تيك_توكن_كور_ينكودينج_ديكود_توكينس_بايتات` | `tiktoken.core.Encoding.decode_tokens_bytes` | دالة |
| `تيك_توكن_كور_ينكودينج_ديكود_سينجل_توكين_بايتات` | `tiktoken.core.Encoding.decode_single_token_bytes` | دالة |
| `تيك_توكن_كور_ينكودينج_ديكود_ويث_وفسيتس` | `tiktoken.core.Encoding.decode_with_offsets` | دالة |
| `تيك_توكن_كور_ينكودينج_سبيسيال_توكينس_ضبط` | `tiktoken.core.Encoding.special_tokens_set` | دالة |
| `تيك_توكن_كور_ينكودينج_يس_سبيسيال_توكين` | `tiktoken.core.Encoding.is_special_token` | دالة |
| `تيك_توكن_كور_ينكودينج_ينكود` | `tiktoken.core.Encoding.encode` | دالة |
| `تيك_توكن_كور_ينكودينج_ينكود_إلى_نومبي` | `tiktoken.core.Encoding.encode_to_numpy` | دالة |
| `تيك_توكن_كور_ينكودينج_ينكود_باتش` | `tiktoken.core.Encoding.encode_batch` | دالة |
| `تيك_توكن_كور_ينكودينج_ينكود_سينجل_توكين` | `tiktoken.core.Encoding.encode_single_token` | دالة |
| `تيك_توكن_كور_ينكودينج_ينكود_ورديناري` | `tiktoken.core.Encoding.encode_ordinary` | دالة |
| `تيك_توكن_كور_ينكودينج_ينكود_ورديناري_باتش` | `tiktoken.core.Encoding.encode_ordinary_batch` | دالة |
| `تيك_توكن_كور_ينكودينج_ينكود_ويث_ونستابل` | `tiktoken.core.Encoding.encode_with_unstable` | دالة |
| `تيك_توكن_موديل_ينكودينج_اسم_فور_موديل` | `tiktoken.model.encoding_name_for_model` | دالة |
| `تيك_توكن_موديل_ينكودينج_فور_موديل` | `tiktoken.model.encoding_for_model` | دالة |
| `تيك_توكن_كور_TYPE_تشيكينج` | `tiktoken.core.TYPE_CHECKING` | ثابت |

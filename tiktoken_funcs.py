"""مولّد تلقائياً — مكتبة tiktoken لـ APL.

عد الرموز لنماذج OpenAI.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tiktoken، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIKTOKEN_FUNCS = {
    "تيك_توكن_حمّل_اقرأ_ملف": "tiktoken.load.read_file",
    "تيك_توكن_حمّل_اقرأ_ملف_مخزّن": "tiktoken.load.read_file_cached",
    "تيك_توكن_حمّل_بيانات_جيم_إلى_ميرجيبل_ب_رانكس": "tiktoken.load.data_gym_to_mergeable_bpe_ranks",
    "تيك_توكن_حمّل_تشيك_هاش": "tiktoken.load.check_hash",
    "تيك_توكن_حمّل_حمّل_تيكتوكين_ب": "tiktoken.load.load_tiktoken_bpe",
    "تيك_توكن_حمّل_فرّغ_تيكتوكين_ب": "tiktoken.load.dump_tiktoken_bpe",
    "تيك_توكن_ريجيستري_جلب_ينكودينج": "tiktoken.registry.get_encoding",
    "تيك_توكن_ريجيستري_قائمة_ينكودينج_ناميس": "tiktoken.registry.list_encoding_names",
    "تيك_توكن_كور_ريس_ديسالويد_سبيسيال_توكين": "tiktoken.core.raise_disallowed_special_token",
    "تيك_توكن_كور_ينكودينج": "tiktoken.core.Encoding",
    "تيك_توكن_كور_ينكودينج_توكين_بيت_قيم": "tiktoken.core.Encoding.token_byte_values",
    "تيك_توكن_كور_ينكودينج_ديكود": "tiktoken.core.Encoding.decode",
    "تيك_توكن_كور_ينكودينج_ديكود_باتش": "tiktoken.core.Encoding.decode_batch",
    "تيك_توكن_كور_ينكودينج_ديكود_بايتات": "tiktoken.core.Encoding.decode_bytes",
    "تيك_توكن_كور_ينكودينج_ديكود_بايتات_باتش": "tiktoken.core.Encoding.decode_bytes_batch",
    "تيك_توكن_كور_ينكودينج_ديكود_توكينس_بايتات": "tiktoken.core.Encoding.decode_tokens_bytes",
    "تيك_توكن_كور_ينكودينج_ديكود_سينجل_توكين_بايتات": "tiktoken.core.Encoding.decode_single_token_bytes",
    "تيك_توكن_كور_ينكودينج_ديكود_ويث_وفسيتس": "tiktoken.core.Encoding.decode_with_offsets",
    "تيك_توكن_كور_ينكودينج_سبيسيال_توكينس_ضبط": "tiktoken.core.Encoding.special_tokens_set",
    "تيك_توكن_كور_ينكودينج_يس_سبيسيال_توكين": "tiktoken.core.Encoding.is_special_token",
    "تيك_توكن_كور_ينكودينج_ينكود": "tiktoken.core.Encoding.encode",
    "تيك_توكن_كور_ينكودينج_ينكود_إلى_نومبي": "tiktoken.core.Encoding.encode_to_numpy",
    "تيك_توكن_كور_ينكودينج_ينكود_باتش": "tiktoken.core.Encoding.encode_batch",
    "تيك_توكن_كور_ينكودينج_ينكود_سينجل_توكين": "tiktoken.core.Encoding.encode_single_token",
    "تيك_توكن_كور_ينكودينج_ينكود_ورديناري": "tiktoken.core.Encoding.encode_ordinary",
    "تيك_توكن_كور_ينكودينج_ينكود_ورديناري_باتش": "tiktoken.core.Encoding.encode_ordinary_batch",
    "تيك_توكن_كور_ينكودينج_ينكود_ويث_ونستابل": "tiktoken.core.Encoding.encode_with_unstable",
    "تيك_توكن_موديل_ينكودينج_اسم_فور_موديل": "tiktoken.model.encoding_name_for_model",
    "تيك_توكن_موديل_ينكودينج_فور_موديل": "tiktoken.model.encoding_for_model",
}

TIKTOKEN_CONSTS = {
    "تيك_توكن_كور_TYPE_تشيكينج": "tiktoken.core.TYPE_CHECKING",
}

IMPORT_MODULES = ['tiktoken', 'tiktoken.core', 'tiktoken.load', 'tiktoken.model', 'tiktoken.registry']
IMPORT_CHECK = r"(?<![\w.])(?:tiktoken)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIKTOKEN_HELP = [
    "# tiktoken - عد الرموز لنماذج OpenAI",
]

_TIKTOKEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tiktoken_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIKTOKEN_CONSTS:
        return TIKTOKEN_CONSTS[word]
    if word in TIKTOKEN_FUNCS:
        return TIKTOKEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIKTOKEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIKTOKEN_TOKEN.sub(_tiktoken_replace, text)

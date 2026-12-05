"""مولّد تلقائياً — مكتبة indexed_zstd لـ APL.

مكتبة indexed_zstd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية indexed_zstd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INDEXED_ZSTD_FUNCS = {
    "ينديكسيد_زستد_ينديكسيد_زستد_ملف": "indexed_zstd.IndexedZstdFile",
    "ينديكسيد_زستد_ينديكسيد_زستد_ملف_افيلابل_بلوك_وفسيتس": "indexed_zstd.IndexedZstdFile.available_block_offsets",
    "ينديكسيد_زستد_ينديكسيد_زستد_ملف_بلوك_وفسيتس": "indexed_zstd.IndexedZstdFile.block_offsets",
    "ينديكسيد_زستد_ينديكسيد_زستد_ملف_بلوك_وفسيتس_كومبليت": "indexed_zstd.IndexedZstdFile.block_offsets_complete",
    "ينديكسيد_زستد_ينديكسيد_زستد_ملف_تيل_كومبريسيد": "indexed_zstd.IndexedZstdFile.tell_compressed",
    "ينديكسيد_زستد_ينديكسيد_زستد_ملف_حجم": "indexed_zstd.IndexedZstdFile.size",
    "ينديكسيد_زستد_ينديكسيد_زستد_ملف_راو": "indexed_zstd.IndexedZstdFileRaw",
    "ينديكسيد_زستد_ينديكسيد_زستد_ملف_راو_أغلق": "indexed_zstd.IndexedZstdFileRaw.close",
    "ينديكسيد_زستد_ينديكسيد_زستد_ملف_راو_ريدابل": "indexed_zstd.IndexedZstdFileRaw.readable",
    "ينديكسيد_زستد_ينديكسيد_زستد_ملف_رقم_من_فراميس": "indexed_zstd.IndexedZstdFile.number_of_frames",
    "ينديكسيد_زستد_ينديكسيد_زستد_ملف_ضبط_بلوك_وفسيتس": "indexed_zstd.IndexedZstdFile.set_block_offsets",
    "ينديكسيد_زستد_ينديكسيد_زستد_ملف_هل_مولتيفرام": "indexed_zstd.IndexedZstdFile.is_multiframe",
}

INDEXED_ZSTD_CONSTS = {
}

IMPORT_MODULES = ['indexed_zstd']
IMPORT_CHECK = r"(?<![\w.])(?:indexed_zstd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INDEXED_ZSTD_HELP = [
    "# indexed_zstd - مكتبة indexed_zstd للغة APL",
]

_INDEXED_ZSTD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _indexed_zstd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INDEXED_ZSTD_CONSTS:
        return INDEXED_ZSTD_CONSTS[word]
    if word in INDEXED_ZSTD_FUNCS:
        return INDEXED_ZSTD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INDEXED_ZSTD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INDEXED_ZSTD_TOKEN.sub(_indexed_zstd_replace, text)

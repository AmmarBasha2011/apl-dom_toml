"""مولّد تلقائياً — مكتبة dom_toml لـ APL.

مكتبة dom_toml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dom_toml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOM_TOML_FUNCS = {
    "دوم_تومل_بارسير_باد_إعداد_خطأ": "dom_toml.parser.BadConfigError",
    "دوم_تومل_بارسير_كونستروكت_مسار": "dom_toml.parser.construct_path",
    "دوم_تومل_بارسير_مجرد_إعداد_بارسير": "dom_toml.parser.AbstractConfigParser",
    "دوم_تومل_بارسير_مجرد_إعداد_بارسير_اسيرت_قيمة_نوع": "dom_toml.parser.AbstractConfigParser.assert_value_type",
    "دوم_تومل_بارسير_مجرد_إعداد_بارسير_اسيرت_نوع": "dom_toml.parser.AbstractConfigParser.assert_type",
    "دوم_تومل_بارسير_مجرد_إعداد_بارسير_اسيرت_ينديكسيد_نوع": "dom_toml.parser.AbstractConfigParser.assert_indexed_type",
    "دوم_تومل_بارسير_مجرد_إعداد_بارسير_بارس": "dom_toml.parser.AbstractConfigParser.parse",
    "دوم_تومل_حمّل": "dom_toml.load",
    "دوم_تومل_دومبس": "dom_toml.dumps",
    "دوم_تومل_ديكودير_تومل_بور_ديكودير": "dom_toml.decoder.TomlPureDecoder",
    "دوم_تومل_ديكودير_تومل_بور_ديكودير_لودس": "dom_toml.decoder.TomlPureDecoder.loads",
    "دوم_تومل_ديكودير_تومل_ديكودير": "dom_toml.decoder.TomlDecoder",
    "دوم_تومل_ديكودير_تومل_ديكودير_لودس": "dom_toml.decoder.TomlDecoder.loads",
    "دوم_تومل_ديكودير_ينلين_تابل_قاموس": "dom_toml.decoder.InlineTableDict",
    "دوم_تومل_فرّغ": "dom_toml.dump",
    "دوم_تومل_لودس": "dom_toml.loads",
    "دوم_تومل_ينكودير_تومل_اري_سيباراتور_ينكودير": "dom_toml.encoder.TomlArraySeparatorEncoder",
    "دوم_تومل_ينكودير_تومل_اري_سيباراتور_ينكودير_فورمات_ينلين_اري": "dom_toml.encoder.TomlArraySeparatorEncoder.format_inline_array",
    "دوم_تومل_ينكودير_تومل_باثليب_ينكودير": "dom_toml.encoder.TomlPathlibEncoder",
    "دوم_تومل_ينكودير_تومل_باثليب_ينكودير_فورمات_ليتيرال": "dom_toml.encoder.TomlPathlibEncoder.format_literal",
    "دوم_تومل_ينكودير_تومل_نومبي_ينكودير": "dom_toml.encoder.TomlNumpyEncoder",
    "دوم_تومل_ينكودير_تومل_نومبي_ينكودير_فورمات_ليتيرال": "dom_toml.encoder.TomlNumpyEncoder.format_literal",
    "دوم_تومل_ينكودير_تومل_ينكودير": "dom_toml.encoder.TomlEncoder",
    "دوم_تومل_ينكودير_تومل_ينكودير_دومبس": "dom_toml.encoder.TomlEncoder.dumps",
    "دوم_تومل_ينكودير_تومل_ينكودير_فورمات_ديسيمال": "dom_toml.encoder.TomlEncoder.format_decimal",
    "دوم_تومل_ينكودير_تومل_ينكودير_فورمات_ليتيرال": "dom_toml.encoder.TomlEncoder.format_literal",
    "دوم_تومل_ينكودير_تومل_ينكودير_فورمات_مفتاح_جزء": "dom_toml.encoder.TomlEncoder.format_key_part",
    "دوم_تومل_ينكودير_تومل_ينكودير_فورمات_نص": "dom_toml.encoder.TomlEncoder.format_string",
    "دوم_تومل_ينكودير_تومل_ينكودير_فورمات_ينلين_اري": "dom_toml.encoder.TomlEncoder.format_inline_array",
    "دوم_تومل_ينكودير_تومل_ينكودير_فورمات_ينلين_تابل": "dom_toml.encoder.TomlEncoder.format_inline_table",
}

DOM_TOML_CONSTS = {
    "دوم_تومل_ينكودير_ARRAY_يندينت": "dom_toml.encoder.ARRAY_INDENT",
}

IMPORT_MODULES = ['dom_toml', 'dom_toml.decoder', 'dom_toml.encoder', 'dom_toml.parser']
IMPORT_CHECK = r"(?<![\w.])(?:dom_toml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOM_TOML_HELP = [
    "# dom_toml - مكتبة dom_toml للغة APL",
]

_DOM_TOML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dom_toml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOM_TOML_CONSTS:
        return DOM_TOML_CONSTS[word]
    if word in DOM_TOML_FUNCS:
        return DOM_TOML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOM_TOML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOM_TOML_TOKEN.sub(_dom_toml_replace, text)

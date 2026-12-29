Last updated: 2026-12-06

# مكتبة dom_toml للغة APL

مكتبة dom_toml للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dom_toml`.

## التثبيت

```
عمار مكتبة تحميل dom_toml
```

أو من داخل مشروعك:

```apl
استورد dom_toml
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dom_toml`، فلازم تكون متسطبة:

```
pip install dom-toml
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 30، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دوم_تومل_بارسير_باد_إعداد_خطأ` | `dom_toml.parser.BadConfigError` | دالة |
| `دوم_تومل_بارسير_كونستروكت_مسار` | `dom_toml.parser.construct_path` | دالة |
| `دوم_تومل_بارسير_مجرد_إعداد_بارسير` | `dom_toml.parser.AbstractConfigParser` | دالة |
| `دوم_تومل_بارسير_مجرد_إعداد_بارسير_اسيرت_قيمة_نوع` | `dom_toml.parser.AbstractConfigParser.assert_value_type` | دالة |
| `دوم_تومل_بارسير_مجرد_إعداد_بارسير_اسيرت_نوع` | `dom_toml.parser.AbstractConfigParser.assert_type` | دالة |
| `دوم_تومل_بارسير_مجرد_إعداد_بارسير_اسيرت_ينديكسيد_نوع` | `dom_toml.parser.AbstractConfigParser.assert_indexed_type` | دالة |
| `دوم_تومل_بارسير_مجرد_إعداد_بارسير_بارس` | `dom_toml.parser.AbstractConfigParser.parse` | دالة |
| `دوم_تومل_حمّل` | `dom_toml.load` | دالة |
| `دوم_تومل_دومبس` | `dom_toml.dumps` | دالة |
| `دوم_تومل_ديكودير_تومل_بور_ديكودير` | `dom_toml.decoder.TomlPureDecoder` | دالة |
| `دوم_تومل_ديكودير_تومل_بور_ديكودير_لودس` | `dom_toml.decoder.TomlPureDecoder.loads` | دالة |
| `دوم_تومل_ديكودير_تومل_ديكودير` | `dom_toml.decoder.TomlDecoder` | دالة |
| `دوم_تومل_ديكودير_تومل_ديكودير_لودس` | `dom_toml.decoder.TomlDecoder.loads` | دالة |
| `دوم_تومل_ديكودير_ينلين_تابل_قاموس` | `dom_toml.decoder.InlineTableDict` | دالة |
| `دوم_تومل_فرّغ` | `dom_toml.dump` | دالة |
| `دوم_تومل_لودس` | `dom_toml.loads` | دالة |
| `دوم_تومل_ينكودير_تومل_اري_سيباراتور_ينكودير` | `dom_toml.encoder.TomlArraySeparatorEncoder` | دالة |
| `دوم_تومل_ينكودير_تومل_اري_سيباراتور_ينكودير_فورمات_ينلين_اري` | `dom_toml.encoder.TomlArraySeparatorEncoder.format_inline_array` | دالة |
| `دوم_تومل_ينكودير_تومل_باثليب_ينكودير` | `dom_toml.encoder.TomlPathlibEncoder` | دالة |
| `دوم_تومل_ينكودير_تومل_باثليب_ينكودير_فورمات_ليتيرال` | `dom_toml.encoder.TomlPathlibEncoder.format_literal` | دالة |
| `دوم_تومل_ينكودير_تومل_نومبي_ينكودير` | `dom_toml.encoder.TomlNumpyEncoder` | دالة |
| `دوم_تومل_ينكودير_تومل_نومبي_ينكودير_فورمات_ليتيرال` | `dom_toml.encoder.TomlNumpyEncoder.format_literal` | دالة |
| `دوم_تومل_ينكودير_تومل_ينكودير` | `dom_toml.encoder.TomlEncoder` | دالة |
| `دوم_تومل_ينكودير_تومل_ينكودير_دومبس` | `dom_toml.encoder.TomlEncoder.dumps` | دالة |
| `دوم_تومل_ينكودير_تومل_ينكودير_فورمات_ديسيمال` | `dom_toml.encoder.TomlEncoder.format_decimal` | دالة |
| `دوم_تومل_ينكودير_تومل_ينكودير_فورمات_ليتيرال` | `dom_toml.encoder.TomlEncoder.format_literal` | دالة |
| `دوم_تومل_ينكودير_تومل_ينكودير_فورمات_مفتاح_جزء` | `dom_toml.encoder.TomlEncoder.format_key_part` | دالة |
| `دوم_تومل_ينكودير_تومل_ينكودير_فورمات_نص` | `dom_toml.encoder.TomlEncoder.format_string` | دالة |
| `دوم_تومل_ينكودير_تومل_ينكودير_فورمات_ينلين_اري` | `dom_toml.encoder.TomlEncoder.format_inline_array` | دالة |
| `دوم_تومل_ينكودير_تومل_ينكودير_فورمات_ينلين_تابل` | `dom_toml.encoder.TomlEncoder.format_inline_table` | دالة |
| `دوم_تومل_ينكودير_ARRAY_يندينت` | `dom_toml.encoder.ARRAY_INDENT` | ثابت |

# مكتبة npe2 للغة APL

مكتبة npe2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `npe2`.

## التثبيت

```
عمار مكتبة تحميل npe2
```

أو من داخل مشروعك:

```apl
استورد npe2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `npe2`، فلازم تكون متسطبة:

```
pip install npe2
```

## الكلمات اللي بتضيفها

**78 عنصراً عربياً** (الدوال: 65، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نب_2_أنواع_اري_ليك` | `npe2.types.ArrayLike` | دالة |
| `نب_2_بلوجين_ماناجير_تكرار_ثيميس` | `npe2.plugin_manager.iter_themes` | دالة |
| `نب_2_بلوجين_ماناجير_تكرار_عينة_بيانات` | `npe2.plugin_manager.iter_sample_data` | دالة |
| `نب_2_بلوجين_ماناجير_تكرار_كومباتيبل_ريديرس` | `npe2.plugin_manager.iter_compatible_readers` | دالة |
| `نب_2_بلوجين_ماناجير_تكرار_كومباتيبل_وريتيرس` | `npe2.plugin_manager.iter_compatible_writers` | دالة |
| `نب_2_بلوجين_ماناجير_تكرار_مانيفيستس` | `npe2.plugin_manager.iter_manifests` | دالة |
| `نب_2_بلوجين_ماناجير_تكرار_مينو` | `npe2.plugin_manager.iter_menu` | دالة |
| `نب_2_بلوجين_ماناجير_تكرار_ويدجيتس` | `npe2.plugin_manager.iter_widgets` | دالة |
| `نب_2_بلوجين_ماناجير_جلب_سوبمينو` | `npe2.plugin_manager.get_submenu` | دالة |
| `نب_2_بلوجين_ماناجير_جلب_شيميد_بلوجينس` | `npe2.plugin_manager.get_shimmed_plugins` | دالة |
| `نب_2_بلوجين_ماناجير_جلب_كوماند` | `npe2.plugin_manager.get_command` | دالة |
| `نب_2_بلوجين_ماناجير_جلب_كونتيكست` | `npe2.plugin_manager.get_context` | دالة |
| `نب_2_بلوجين_ماناجير_جلب_مانيفيست` | `npe2.plugin_manager.get_manifest` | دالة |
| `نب_2_بلوجين_ماناجير_جلب_وريتير` | `npe2.plugin_manager.get_writer` | دالة |
| `نب_2_بلوجين_ماناجير_ديسابل` | `npe2.plugin_manager.disable` | دالة |
| `نب_2_بلوجين_ماناجير_ديسكوفير` | `npe2.plugin_manager.discover` | دالة |
| `نب_2_بلوجين_ماناجير_ريجيستير` | `npe2.plugin_manager.register` | دالة |
| `نب_2_بلوجين_ماناجير_عطّل` | `npe2.plugin_manager.deactivate` | دالة |
| `نب_2_بلوجين_ماناجير_فعّل` | `npe2.plugin_manager.activate` | دالة |
| `نب_2_بلوجين_ماناجير_فهرس_نب_1_ادابتيرس` | `npe2.plugin_manager.index_npe1_adapters` | دالة |
| `نب_2_بلوجين_ماناجير_قاموس` | `npe2.plugin_manager.dict` | دالة |
| `نب_2_بلوجين_ماناجير_مينوس` | `npe2.plugin_manager.menus` | دالة |
| `نب_2_بلوجين_ماناجير_هل_ديسابليد` | `npe2.plugin_manager.is_disabled` | دالة |
| `نب_2_بلوجين_ماناجير_ونريجيستير` | `npe2.plugin_manager.unregister` | دالة |
| `نب_2_بلوجين_ماناجير_ينابل` | `npe2.plugin_manager.enable` | دالة |
| `نب_2_بلوجين_ماناجير_ينستانك` | `npe2.plugin_manager.instance` | دالة |
| `نب_2_كلي_بارس` | `npe2.cli.parse` | دالة |
| `نب_2_كلي_ذاكرة_مؤقتة` | `npe2.cli.cache` | دالة |
| `نب_2_كلي_فاليدات` | `npe2.cli.validate` | دالة |
| `نب_2_كلي_فورمات` | `npe2.cli.Format` | دالة |
| `نب_2_كلي_فيتش` | `npe2.cli.fetch` | دالة |
| `نب_2_كلي_قائمة` | `npe2.cli.list_` | دالة |
| `نب_2_كلي_قائمة_فورمات` | `npe2.cli.ListFormat` | دالة |
| `نب_2_كلي_كومبيل` | `npe2.cli.compile` | دالة |
| `نب_2_كلي_كونفيرت` | `npe2.cli.convert` | دالة |
| `نب_2_كلي_مين` | `npe2.cli.main` | دالة |
| `نب_2_مانيفيست_ستشيما_بلوجين_مانيفيست` | `npe2.manifest.schema.PluginManifest` | دالة |
| `نب_2_مانيفيست_ستشيما_بلوجين_مانيفيست_جسون` | `npe2.manifest.schema.PluginManifest.json` | دالة |
| `نب_2_مانيفيست_ستشيما_بلوجين_مانيفيست_ديسكوفير` | `npe2.manifest.schema.PluginManifest.discover` | دالة |
| `نب_2_مانيفيست_ستشيما_بلوجين_مانيفيست_فاليدات_يمبورتس` | `npe2.manifest.schema.PluginManifest.validate_imports` | دالة |
| `نب_2_مانيفيست_ستشيما_بلوجين_مانيفيست_فروم_ديستريبوتيون` | `npe2.manifest.schema.PluginManifest.from_distribution` | دالة |
| `نب_2_مانيفيست_ستشيما_بلوجين_مانيفيست_موديل_بوست_ينيت` | `npe2.manifest.schema.PluginManifest.model_post_init` | دالة |
| `نب_2_مانيفيست_ستشيما_ديسكوفير_ريسولتس` | `npe2.manifest.schema.DiscoverResults` | دالة |
| `نب_2_مانيفيست_ستشيما_ديسكوفيري_بلوكيد` | `npe2.manifest.schema.discovery_blocked` | دالة |
| `نب_2_مانيفيست_ستشيما_كاتيجوري` | `npe2.manifest.schema.Category` | دالة |
| `نب_2_مانيفيست_وتيلس_ديب_حدّث` | `npe2.manifest.utils.deep_update` | دالة |
| `نب_2_مانيفيست_وتيلس_ساف_مفتاح` | `npe2.manifest.utils.safe_key` | دالة |
| `نب_2_مانيفيست_وتيلس_ف_1_إلى_ف_2` | `npe2.manifest.utils.v1_to_v2` | دالة |
| `نب_2_مانيفيست_وتيلس_ف_2_إلى_ف_1` | `npe2.manifest.utils.v2_to_v1` | دالة |
| `نب_2_مانيفيست_وتيلس_فيرسيون` | `npe2.manifest.utils.Version` | دالة |
| `نب_2_مانيفيست_وتيلس_فيرسيون_إلى_صف` | `npe2.manifest.utils.Version.to_tuple` | دالة |
| `نب_2_مانيفيست_وتيلس_فيرسيون_بارس` | `npe2.manifest.utils.Version.parse` | دالة |
| `نب_2_مانيفيست_وتيلس_ميرج_كونتريبوتيونس` | `npe2.manifest.utils.merge_contributions` | دالة |
| `نب_2_مانيفيست_وتيلس_ميرج_مانيفيستس` | `npe2.manifest.utils.merge_manifests` | دالة |
| `نب_2_مانيفيست_وتيلس_يكسيكوتابل` | `npe2.manifest.utils.Executable` | دالة |
| `نب_2_مانيفيست_وتيلس_يكسيكوتابل_جلب_كالابل` | `npe2.manifest.utils.Executable.get_callable` | دالة |
| `نب_2_مانيفيست_وتيلس_يكسيكوتابل_موديل_بوست_ينيت` | `npe2.manifest.utils.Executable.model_post_init` | دالة |
| `نب_2_مانيفيست_وتيلس_يكسيكوتابل_يكسيك` | `npe2.manifest.utils.Executable.exec` | دالة |
| `نب_2_مانيفيست_وتيلس_يمبورت_بيثون_اسم` | `npe2.manifest.utils.import_python_name` | دالة |
| `نب_2_يمبليمينتس_عند_عطّل` | `npe2.implements.on_deactivate` | دالة |
| `نب_2_يمبليمينتس_عند_فعّل` | `npe2.implements.on_activate` | دالة |
| `نب_2_يو_وتيلس_اقرأ` | `npe2.io_utils.read` | دالة |
| `نب_2_يو_وتيلس_اقرأ_جلب_ريدير` | `npe2.io_utils.read_get_reader` | دالة |
| `نب_2_يو_وتيلس_اكتب` | `npe2.io_utils.write` | دالة |
| `نب_2_يو_وتيلس_اكتب_جلب_وريتير` | `npe2.io_utils.write_get_writer` | دالة |
| `نب_2_أنواع_TYPE_تشيكينج` | `npe2.types.TYPE_CHECKING` | ثابت |
| `نب_2_كلي_TYPE_تشيكينج` | `npe2.cli.TYPE_CHECKING` | ثابت |
| `نب_2_كلي_سينتاكس_THME` | `npe2.cli.SYNTAX_THME` | ثابت |
| `نب_2_كلي_سينتاكس_باكجراوند` | `npe2.cli.SYNTAX_BACKGROUND` | ثابت |
| `نب_2_مانيفيست_ENTRY_POINT` | `npe2.manifest.ENTRY_POINT` | ثابت |
| `نب_2_مانيفيست_ستشيما_ENTRY_POINT` | `npe2.manifest.schema.ENTRY_POINT` | ثابت |
| `نب_2_مانيفيست_ستشيما_NPE1_ENTRY_POINT` | `npe2.manifest.schema.NPE1_ENTRY_POINT` | ثابت |
| `نب_2_مانيفيست_ستشيما_ستشيما_فيرسيون` | `npe2.manifest.schema.SCHEMA_VERSION` | ثابت |
| `نب_2_مانيفيست_ستشيما_كاتيجوري_IO` | `npe2.manifest.schema.Category.IO` | ثابت |
| `نب_2_مانيفيست_وتيلس_SHIM_NAME_بريفيكس` | `npe2.manifest.utils.SHIM_NAME_PREFIX` | ثابت |
| `نب_2_مانيفيست_وتيلس_TYPE_تشيكينج` | `npe2.manifest.utils.TYPE_CHECKING` | ثابت |
| `نب_2_يمبليمينتس_CHECK_ARGS_PARAM` | `npe2.implements.CHECK_ARGS_PARAM` | ثابت |
| `نب_2_يو_وتيلس_TYPE_تشيكينج` | `npe2.io_utils.TYPE_CHECKING` | ثابت |

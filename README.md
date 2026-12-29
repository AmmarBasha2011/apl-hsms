Last updated: 2026-12-07

# مكتبة hsms للغة APL

مكتبة hsms للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hsms`.

## التثبيت

```
عمار مكتبة تحميل hsms
```

أو من داخل مشروعك:

```apl
استورد hsms
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hsms`، فلازم تكون متسطبة:

```
pip install hsms
```

## الكلمات اللي بتضيفها

**124 عنصراً عربياً** (الدوال: 109، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هسمس_بروسيس_سيجن_بارتيال_سيجناتور_ميتاداتا_فور_هسم` | `hsms.process.sign.partial_signature_metadata_for_hsm` | دالة |
| `هسمس_بروسيس_سيجن_بويلد_مجموع_هينتس_لوكوب` | `hsms.process.sign.build_sum_hints_lookup` | دالة |
| `هسمس_بروسيس_سيجن_بويلد_مسار_هينتس_لوكوب` | `hsms.process.sign.build_path_hints_lookup` | دالة |
| `هسمس_بروسيس_سيجن_جينيرات_سينثيتيك_وفسيت_سيجناتوريس` | `hsms.process.sign.generate_synthetic_offset_signatures` | دالة |
| `هسمس_بروسيس_سيجن_جينيرات_فيريفي_أزواج` | `hsms.process.sign.generate_verify_pairs` | دالة |
| `هسمس_بروسيس_سيجن_سيجن` | `hsms.process.sign.sign` | دالة |
| `هسمس_بروسيس_سيجن_سيجن_فور_كوين_سبيند` | `hsms.process.sign.sign_for_coin_spend` | دالة |
| `هسمس_بروسيس_سيجن_سيجناتور_ميتاداتا` | `hsms.process.sign.SignatureMetadata` | دالة |
| `هسمس_بروسيس_سيجن_سيكريت_مفتاح_فور_بوبليك_مفتاح` | `hsms.process.sign.secret_key_for_public_key` | دالة |
| `هسمس_بروسيس_سيجن_فيريفي_أزواج_فور_كونديتيونس` | `hsms.process.sign.verify_pairs_for_conditions` | دالة |
| `هسمس_بروسيس_سيجن_كونديتيونس_فور_كوين_سبيند` | `hsms.process.sign.conditions_for_coin_spend` | دالة |
| `هسمس_ديبوج_ديبوج_سبيند_بوندل_ديبوج_سبيند_بوندل` | `hsms.debug.debug_spend_bundle.debug_spend_bundle` | دالة |
| `هسمس_ديبوج_ديبوج_سبيند_بوندل_ديساسيمبل` | `hsms.debug.debug_spend_bundle.disassemble` | دالة |
| `هسمس_ديبوج_ديبوج_سبيند_بوندل_فرّغ_كوين` | `hsms.debug.debug_spend_bundle.dump_coin` | دالة |
| `هسمس_ديبوج_ديبوج_سبيند_بوندل_كوين_اس_بروجرام` | `hsms.debug.debug_spend_bundle.coin_as_program` | دالة |
| `هسمس_كلفم_ديساسم_ديساسيمبل` | `hsms.clvm.disasm.disassemble` | دالة |
| `هسمس_كلفم_ديساسم_فورمات_بروجرام` | `hsms.clvm.disasm.format_program` | دالة |
| `هسمس_كلفم_ديساسم_فورمات_زوج` | `hsms.clvm.disasm.format_pair` | دالة |
| `هسمس_كلفم_ديساسم_نوع_فور_اتوم` | `hsms.clvm.disasm.type_for_atom` | دالة |
| `هسمس_كلفم_سيرد_أنواع_فور_فيلدس` | `hsms.clvm_serde.types_for_fields` | دالة |
| `هسمس_كلفم_سيرد_إلى_بروجرام_فور_نوع` | `hsms.clvm_serde.to_program_for_type` | دالة |
| `هسمس_كلفم_سيرد_اقرأ_بايتات` | `hsms.clvm_serde.read_bytes` | دالة |
| `هسمس_كلفم_سيرد_اقرأ_صحيح` | `hsms.clvm_serde.read_int` | دالة |
| `هسمس_كلفم_سيرد_اقرأ_نص` | `hsms.clvm_serde.read_str` | دالة |
| `هسمس_كلفم_سيرد_دي_فور_صف_فروجال` | `hsms.clvm_serde.de_for_tuple_frugal` | دالة |
| `هسمس_كلفم_سيرد_ديسير_داتاكلاس` | `hsms.clvm_serde.deser_dataclass` | دالة |
| `هسمس_كلفم_سيرد_ديسير_فور_صف` | `hsms.clvm_serde.deser_for_tuple` | دالة |
| `هسمس_كلفم_سيرد_ديسير_فور_قائمة` | `hsms.clvm_serde.deser_for_list` | دالة |
| `هسمس_كلفم_سيرد_ديسير_فور_وبتيونال` | `hsms.clvm_serde.deser_for_optional` | دالة |
| `هسمس_كلفم_سيرد_سير_داتاكلاس` | `hsms.clvm_serde.ser_dataclass` | دالة |
| `هسمس_كلفم_سيرد_سير_فور_صف_فروجال` | `hsms.clvm_serde.ser_for_tuple_frugal` | دالة |
| `هسمس_كلفم_سيرد_سيرياليز_فور_صف` | `hsms.clvm_serde.serialize_for_tuple` | دالة |
| `هسمس_كلفم_سيرد_سيرياليز_فور_قائمة` | `hsms.clvm_serde.serialize_for_list` | دالة |
| `هسمس_كلفم_سيرد_سيرياليز_فور_وبتيونال` | `hsms.clvm_serde.serialize_for_optional` | دالة |
| `هسمس_كلفم_سيرد_صف_فروجال` | `hsms.clvm_serde.tuple_frugal` | دالة |
| `هسمس_كلفم_سيرد_فروجال` | `hsms.clvm_serde.Frugal` | دالة |
| `هسمس_كلفم_سيرد_فروم_بروجرام_فور_نوع` | `hsms.clvm_serde.from_program_for_type` | دالة |
| `هسمس_كلفم_سيرد_فيل_ديسير` | `hsms.clvm_serde.fail_deser` | دالة |
| `هسمس_كلفم_سيرد_فيل_سير` | `hsms.clvm_serde.fail_ser` | دالة |
| `هسمس_كلفم_سيرد_ينكودينج_خطأ` | `hsms.clvm_serde.EncodingError` | دالة |
| `هسمس_كمدس_بوسير_جين_بايتات_32_فرومهيكس` | `hsms.cmds.poser_gen.bytes32_fromhex` | دالة |
| `هسمس_كمدس_بوسير_جين_مين` | `hsms.cmds.poser_gen.main` | دالة |
| `هسمس_كمدس_بوسير_فيريفي_إنشاء_بارسير` | `hsms.cmds.poser_verify.create_parser` | دالة |
| `هسمس_كمدس_بوسير_فيريفي_بايتات_32_فرومهيكس` | `hsms.cmds.poser_verify.bytes32_fromhex` | دالة |
| `هسمس_كمدس_بوسير_فيريفي_مين` | `hsms.cmds.poser_verify.main` | دالة |
| `هسمس_كمدس_قرينت_إنشاء_بارسير` | `hsms.cmds.qrint.create_parser` | دالة |
| `هسمس_كمدس_قرينت_ديكود` | `hsms.cmds.qrint.decode` | دالة |
| `هسمس_كمدس_قرينت_قرينت` | `hsms.cmds.qrint.qrint` | دالة |
| `هسمس_كمدس_قرينت_ملف_ور_نص` | `hsms.cmds.qrint.file_or_string` | دالة |
| `هسمس_كمدس_قرينت_مين` | `hsms.cmds.qrint.main` | دالة |
| `هسمس_كمدس_قرينت_ينكود` | `hsms.cmds.qrint.encode` | دالة |
| `هسمس_كمدس_هسم_تيست_سبيند_إنشاء_بارسير` | `hsms.cmds.hsm_test_spend.create_parser` | دالة |
| `هسمس_كمدس_هسم_تيست_سبيند_مين` | `hsms.cmds.hsm_test_spend.main` | دالة |
| `هسمس_كمدس_هسم_تيست_سبيند_هسم_تيست_سبيند` | `hsms.cmds.hsm_test_spend.hsm_test_spend` | دالة |
| `هسمس_كمدس_هسم_فرّغ_سب_إنشاء_بارسير` | `hsms.cmds.hsm_dump_sb.create_parser` | دالة |
| `هسمس_كمدس_هسم_فرّغ_سب_ملف_ور_نص` | `hsms.cmds.hsm_dump_sb.file_or_string` | دالة |
| `هسمس_كمدس_هسم_فرّغ_سب_مين` | `hsms.cmds.hsm_dump_sb.main` | دالة |
| `هسمس_كمدس_هسم_فرّغ_سب_هسمس_فرّغ_سب` | `hsms.cmds.hsm_dump_sb.hsms_dump_sb` | دالة |
| `هسمس_كمدس_هسم_فرّغ_وس_إنشاء_بارسير` | `hsms.cmds.hsm_dump_us.create_parser` | دالة |
| `هسمس_كمدس_هسم_فرّغ_وس_فرومهيكس_ور_قرينت` | `hsms.cmds.hsm_dump_us.fromhex_or_qrint` | دالة |
| `هسمس_كمدس_هسم_فرّغ_وس_ملف_ور_نص` | `hsms.cmds.hsm_dump_us.file_or_string` | دالة |
| `هسمس_كمدس_هسم_فرّغ_وس_مين` | `hsms.cmds.hsm_dump_us.main` | دالة |
| `هسمس_كمدس_هسم_فرّغ_وس_هسمس_فرّغ_وس` | `hsms.cmds.hsm_dump_us.hsms_dump_us` | دالة |
| `هسمس_كمدس_هسمبك_مين` | `hsms.cmds.hsmpk.main` | دالة |
| `هسمس_كمدس_هسمجين_مين` | `hsms.cmds.hsmgen.main` | دالة |
| `هسمس_كمدس_هسمس_إنشاء_بارسير` | `hsms.cmds.hsms.create_parser` | دالة |
| `هسمس_كمدس_هسمس_إنشاء_ونسيجنيد_سبيند_بيبيلين` | `hsms.cmds.hsms.create_unsigned_spend_pipeline` | دالة |
| `هسمس_كمدس_هسمس_ادريس_فور_بوزل_هاش` | `hsms.cmds.hsms.address_for_puzzle_hash` | دالة |
| `هسمس_كمدس_هسمس_بارس_بريفات_مفتاح_ملف` | `hsms.cmds.hsms.parse_private_key_file` | دالة |
| `هسمس_كمدس_هسمس_تشيك_وك` | `hsms.cmds.hsms.check_ok` | دالة |
| `هسمس_كمدس_هسمس_ريبلاك_ويث_جبج_بيب` | `hsms.cmds.hsms.replace_with_gpg_pipe` | دالة |
| `هسمس_كمدس_هسمس_سوماريز_ونسيجنيد_سبيند` | `hsms.cmds.hsms.summarize_unsigned_spend` | دالة |
| `هسمس_كمدس_هسمس_مين` | `hsms.cmds.hsms.main` | دالة |
| `هسمس_كمدس_هسمس_هسمس` | `hsms.cmds.hsms.hsms` | دالة |
| `هسمس_كمدس_هسمس_ونسيجنيد_سبيند_فروم_بلوب` | `hsms.cmds.hsms.unsigned_spend_from_blob` | دالة |
| `هسمس_كمدس_هسمويزارد_إنشاء_بارسير` | `hsms.cmds.hsmwizard.create_parser` | دالة |
| `هسمس_كمدس_هسمويزارد_انتظار_فور_وسب_ماونت` | `hsms.cmds.hsmwizard.wait_for_usb_mount` | دالة |
| `هسمس_كمدس_هسمويزارد_جينيرات_سيكريت` | `hsms.cmds.hsmwizard.generate_secret` | دالة |
| `هسمس_كمدس_هسمويزارد_مين` | `hsms.cmds.hsmwizard.main` | دالة |
| `هسمس_كمدس_هسميرج_إنشاء_بارسير` | `hsms.cmds.hsmmerge.create_parser` | دالة |
| `هسمس_كمدس_هسميرج_إنشاء_سبيند_بوندل` | `hsms.cmds.hsmmerge.create_spend_bundle` | دالة |
| `هسمس_كمدس_هسميرج_ملف_ور_نص` | `hsms.cmds.hsmmerge.file_or_string` | دالة |
| `هسمس_كمدس_هسميرج_مين` | `hsms.cmds.hsmmerge.main` | دالة |
| `هسمس_كمدس_هسميرج_هسمسميرج` | `hsms.cmds.hsmmerge.hsmsmerge` | دالة |
| `هسمس_كور_سيجنينج_هينتس_مجموع_هينت` | `hsms.core.signing_hints.SumHint` | دالة |
| `هسمس_كور_سيجنينج_هينتس_مجموع_هينت_فينال_بوبليك_مفتاح` | `hsms.core.signing_hints.SumHint.final_public_key` | دالة |
| `هسمس_كور_سيجنينج_هينتس_مسار_هينت` | `hsms.core.signing_hints.PathHint` | دالة |
| `هسمس_كور_سيجنينج_هينتس_مسار_هينت_بوبليك_مفتاح` | `hsms.core.signing_hints.PathHint.public_key` | دالة |
| `هسمس_كور_ونسيجنيد_سبيند_إلى_ستوراج` | `hsms.core.unsigned_spend.to_storage` | دالة |
| `هسمس_كور_ونسيجنيد_سبيند_سيجناتور_معلومات` | `hsms.core.unsigned_spend.SignatureInfo` | دالة |
| `هسمس_كور_ونسيجنيد_سبيند_فروم_ستوراج` | `hsms.core.unsigned_spend.from_storage` | دالة |
| `هسمس_كور_ونسيجنيد_سبيند_ونسيجنيد_سبيند` | `hsms.core.unsigned_spend.UnsignedSpend` | دالة |
| `هسمس_كور_ونسيجنيد_سبيند_ونسيجنيد_سبيند_فروم_بايتات` | `hsms.core.unsigned_spend.UnsignedSpend.from_bytes` | دالة |
| `هسمس_كونسينسوس_كونديتيونس_كونديتيونس_حسب_وبكود` | `hsms.consensus.conditions.conditions_by_opcode` | دالة |
| `هسمس_وتيل_بيت_تشونكس_إنشاء_تشونكس_فور_بلوب` | `hsms.util.byte_chunks.create_chunks_for_blob` | دالة |
| `هسمس_وتيل_بيت_تشونكس_بلوب_فور_تشونكس` | `hsms.util.byte_chunks.blob_for_chunks` | دالة |
| `هسمس_وتيل_بيت_تشونكس_بلوب_فور_زليب_تشونكس` | `hsms.util.byte_chunks.blob_for_zlib_chunks` | دالة |
| `هسمس_وتيل_بيت_تشونكس_تشونكس_فور_زليب_بلوب` | `hsms.util.byte_chunks.chunks_for_zlib_blob` | دالة |
| `هسمس_وتيل_بيت_تشونكس_مقطع_اسيمبلير` | `hsms.util.byte_chunks.ChunkAssembler` | دالة |
| `هسمس_وتيل_بيت_تشونكس_مقطع_اسيمبلير_أضف_مقطع` | `hsms.util.byte_chunks.ChunkAssembler.add_chunk` | دالة |
| `هسمس_وتيل_بيت_تشونكس_مقطع_اسيمبلير_اسيمبل` | `hsms.util.byte_chunks.ChunkAssembler.assemble` | دالة |
| `هسمس_وتيل_بيت_تشونكس_مقطع_اسيمبلير_ستاتوس` | `hsms.util.byte_chunks.ChunkAssembler.status` | دالة |
| `هسمس_وتيل_بيت_تشونكس_مقطع_اسيمبلير_هل_اسيمبليد` | `hsms.util.byte_chunks.ChunkAssembler.is_assembled` | دالة |
| `هسمس_وتيل_بيت_تشونكس_وبتيمال_مقطع_حجم_فور_أقصى_مقطع_حجم` | `hsms.util.byte_chunks.optimal_chunk_size_for_max_chunk_size` | دالة |
| `هسمس_وتيل_قرينت_ينكودينج_ا_2_ب_قرينت` | `hsms.util.qrint_encoding.a2b_qrint` | دالة |
| `هسمس_وتيل_قرينت_ينكودينج_ا_2_ب_قرينت_بيلود` | `hsms.util.qrint_encoding.a2b_qrint_payload` | دالة |
| `هسمس_وتيل_قرينت_ينكودينج_ب_2_ا_قرينت` | `hsms.util.qrint_encoding.b2a_qrint` | دالة |
| `هسمس_وتيل_قرينت_ينكودينج_ب_2_ا_قرينت_بيلود` | `hsms.util.qrint_encoding.b2a_qrint_payload` | دالة |
| `هسمس_وتيل_نوع_تري_نوع_تري` | `hsms.util.type_tree.TypeTree` | دالة |
| `هسمس_بروسيس_سيجن_AGG_SIG_ME` | `hsms.process.sign.AGG_SIG_ME` | ثابت |
| `هسمس_بروسيس_سيجن_AGG_SIG_ونساف` | `hsms.process.sign.AGG_SIG_UNSAFE` | ثابت |
| `هسمس_بروسيس_سيجن_MAX_COST` | `hsms.process.sign.MAX_COST` | ثابت |
| `هسمس_ديبوج_ديبوج_سبيند_بوندل_AGG_SIG_ME_اديتيونال_DATA` | `hsms.debug.debug_spend_bundle.AGG_SIG_ME_ADDITIONAL_DATA` | ثابت |
| `هسمس_ديبوج_ديبوج_سبيند_بوندل_MAX_COST` | `hsms.debug.debug_spend_bundle.MAX_COST` | ثابت |
| `هسمس_كلفم_ديساسم_برينتابل` | `hsms.clvm.disasm.PRINTABLE` | ثابت |
| `هسمس_كمدس_بوسير_جين_افتراضي_بارينت_COIN_ID` | `hsms.cmds.poser_gen.DEFAULT_PARENT_COIN_ID` | ثابت |
| `هسمس_كمدس_بوسير_جين_ديسكريبتيون` | `hsms.cmds.poser_gen.DESCRIPTION` | ثابت |
| `هسمس_كمدس_بوسير_جين_يبيلوج` | `hsms.cmds.poser_gen.EPILOG` | ثابت |
| `هسمس_كمدس_بوسير_فيريفي_افتراضي_بارينت_COIN_ID` | `hsms.cmds.poser_verify.DEFAULT_PARENT_COIN_ID` | ثابت |
| `هسمس_كمدس_بوسير_فيريفي_ديسكريبتيون` | `hsms.cmds.poser_verify.DESCRIPTION` | ثابت |
| `هسمس_كمدس_بوسير_فيريفي_يبيلوج` | `hsms.cmds.poser_verify.EPILOG` | ثابت |
| `هسمس_كمدس_هسم_تيست_سبيند_إنشاء_COIN` | `hsms.cmds.hsm_test_spend.CREATE_COIN` | ثابت |
| `هسمس_كمدس_هسم_تيست_سبيند_افتراضي_هيدين_بوزل_HASH` | `hsms.cmds.hsm_test_spend.DEFAULT_HIDDEN_PUZZLE_HASH` | ثابت |
| `هسمس_كمدس_هسم_تيست_سبيند_مينيت_AGG_SIG_ME_اديتيونال_DATA` | `hsms.cmds.hsm_test_spend.MAINNET_AGG_SIG_ME_ADDITIONAL_DATA` | ثابت |

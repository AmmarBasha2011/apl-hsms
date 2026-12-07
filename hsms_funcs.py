"""مولّد تلقائياً — مكتبة hsms لـ APL.

مكتبة hsms للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hsms، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HSMS_FUNCS = {
    "هسمس_بروسيس_سيجن_بارتيال_سيجناتور_ميتاداتا_فور_هسم": "hsms.process.sign.partial_signature_metadata_for_hsm",
    "هسمس_بروسيس_سيجن_بويلد_مجموع_هينتس_لوكوب": "hsms.process.sign.build_sum_hints_lookup",
    "هسمس_بروسيس_سيجن_بويلد_مسار_هينتس_لوكوب": "hsms.process.sign.build_path_hints_lookup",
    "هسمس_بروسيس_سيجن_جينيرات_سينثيتيك_وفسيت_سيجناتوريس": "hsms.process.sign.generate_synthetic_offset_signatures",
    "هسمس_بروسيس_سيجن_جينيرات_فيريفي_أزواج": "hsms.process.sign.generate_verify_pairs",
    "هسمس_بروسيس_سيجن_سيجن": "hsms.process.sign.sign",
    "هسمس_بروسيس_سيجن_سيجن_فور_كوين_سبيند": "hsms.process.sign.sign_for_coin_spend",
    "هسمس_بروسيس_سيجن_سيجناتور_ميتاداتا": "hsms.process.sign.SignatureMetadata",
    "هسمس_بروسيس_سيجن_سيكريت_مفتاح_فور_بوبليك_مفتاح": "hsms.process.sign.secret_key_for_public_key",
    "هسمس_بروسيس_سيجن_فيريفي_أزواج_فور_كونديتيونس": "hsms.process.sign.verify_pairs_for_conditions",
    "هسمس_بروسيس_سيجن_كونديتيونس_فور_كوين_سبيند": "hsms.process.sign.conditions_for_coin_spend",
    "هسمس_ديبوج_ديبوج_سبيند_بوندل_ديبوج_سبيند_بوندل": "hsms.debug.debug_spend_bundle.debug_spend_bundle",
    "هسمس_ديبوج_ديبوج_سبيند_بوندل_ديساسيمبل": "hsms.debug.debug_spend_bundle.disassemble",
    "هسمس_ديبوج_ديبوج_سبيند_بوندل_فرّغ_كوين": "hsms.debug.debug_spend_bundle.dump_coin",
    "هسمس_ديبوج_ديبوج_سبيند_بوندل_كوين_اس_بروجرام": "hsms.debug.debug_spend_bundle.coin_as_program",
    "هسمس_كلفم_ديساسم_ديساسيمبل": "hsms.clvm.disasm.disassemble",
    "هسمس_كلفم_ديساسم_فورمات_بروجرام": "hsms.clvm.disasm.format_program",
    "هسمس_كلفم_ديساسم_فورمات_زوج": "hsms.clvm.disasm.format_pair",
    "هسمس_كلفم_ديساسم_نوع_فور_اتوم": "hsms.clvm.disasm.type_for_atom",
    "هسمس_كلفم_سيرد_أنواع_فور_فيلدس": "hsms.clvm_serde.types_for_fields",
    "هسمس_كلفم_سيرد_إلى_بروجرام_فور_نوع": "hsms.clvm_serde.to_program_for_type",
    "هسمس_كلفم_سيرد_اقرأ_بايتات": "hsms.clvm_serde.read_bytes",
    "هسمس_كلفم_سيرد_اقرأ_صحيح": "hsms.clvm_serde.read_int",
    "هسمس_كلفم_سيرد_اقرأ_نص": "hsms.clvm_serde.read_str",
    "هسمس_كلفم_سيرد_دي_فور_صف_فروجال": "hsms.clvm_serde.de_for_tuple_frugal",
    "هسمس_كلفم_سيرد_ديسير_داتاكلاس": "hsms.clvm_serde.deser_dataclass",
    "هسمس_كلفم_سيرد_ديسير_فور_صف": "hsms.clvm_serde.deser_for_tuple",
    "هسمس_كلفم_سيرد_ديسير_فور_قائمة": "hsms.clvm_serde.deser_for_list",
    "هسمس_كلفم_سيرد_ديسير_فور_وبتيونال": "hsms.clvm_serde.deser_for_optional",
    "هسمس_كلفم_سيرد_سير_داتاكلاس": "hsms.clvm_serde.ser_dataclass",
    "هسمس_كلفم_سيرد_سير_فور_صف_فروجال": "hsms.clvm_serde.ser_for_tuple_frugal",
    "هسمس_كلفم_سيرد_سيرياليز_فور_صف": "hsms.clvm_serde.serialize_for_tuple",
    "هسمس_كلفم_سيرد_سيرياليز_فور_قائمة": "hsms.clvm_serde.serialize_for_list",
    "هسمس_كلفم_سيرد_سيرياليز_فور_وبتيونال": "hsms.clvm_serde.serialize_for_optional",
    "هسمس_كلفم_سيرد_صف_فروجال": "hsms.clvm_serde.tuple_frugal",
    "هسمس_كلفم_سيرد_فروجال": "hsms.clvm_serde.Frugal",
    "هسمس_كلفم_سيرد_فروم_بروجرام_فور_نوع": "hsms.clvm_serde.from_program_for_type",
    "هسمس_كلفم_سيرد_فيل_ديسير": "hsms.clvm_serde.fail_deser",
    "هسمس_كلفم_سيرد_فيل_سير": "hsms.clvm_serde.fail_ser",
    "هسمس_كلفم_سيرد_ينكودينج_خطأ": "hsms.clvm_serde.EncodingError",
    "هسمس_كمدس_بوسير_جين_بايتات_32_فرومهيكس": "hsms.cmds.poser_gen.bytes32_fromhex",
    "هسمس_كمدس_بوسير_جين_مين": "hsms.cmds.poser_gen.main",
    "هسمس_كمدس_بوسير_فيريفي_إنشاء_بارسير": "hsms.cmds.poser_verify.create_parser",
    "هسمس_كمدس_بوسير_فيريفي_بايتات_32_فرومهيكس": "hsms.cmds.poser_verify.bytes32_fromhex",
    "هسمس_كمدس_بوسير_فيريفي_مين": "hsms.cmds.poser_verify.main",
    "هسمس_كمدس_قرينت_إنشاء_بارسير": "hsms.cmds.qrint.create_parser",
    "هسمس_كمدس_قرينت_ديكود": "hsms.cmds.qrint.decode",
    "هسمس_كمدس_قرينت_قرينت": "hsms.cmds.qrint.qrint",
    "هسمس_كمدس_قرينت_ملف_ور_نص": "hsms.cmds.qrint.file_or_string",
    "هسمس_كمدس_قرينت_مين": "hsms.cmds.qrint.main",
    "هسمس_كمدس_قرينت_ينكود": "hsms.cmds.qrint.encode",
    "هسمس_كمدس_هسم_تيست_سبيند_إنشاء_بارسير": "hsms.cmds.hsm_test_spend.create_parser",
    "هسمس_كمدس_هسم_تيست_سبيند_مين": "hsms.cmds.hsm_test_spend.main",
    "هسمس_كمدس_هسم_تيست_سبيند_هسم_تيست_سبيند": "hsms.cmds.hsm_test_spend.hsm_test_spend",
    "هسمس_كمدس_هسم_فرّغ_سب_إنشاء_بارسير": "hsms.cmds.hsm_dump_sb.create_parser",
    "هسمس_كمدس_هسم_فرّغ_سب_ملف_ور_نص": "hsms.cmds.hsm_dump_sb.file_or_string",
    "هسمس_كمدس_هسم_فرّغ_سب_مين": "hsms.cmds.hsm_dump_sb.main",
    "هسمس_كمدس_هسم_فرّغ_سب_هسمس_فرّغ_سب": "hsms.cmds.hsm_dump_sb.hsms_dump_sb",
    "هسمس_كمدس_هسم_فرّغ_وس_إنشاء_بارسير": "hsms.cmds.hsm_dump_us.create_parser",
    "هسمس_كمدس_هسم_فرّغ_وس_فرومهيكس_ور_قرينت": "hsms.cmds.hsm_dump_us.fromhex_or_qrint",
    "هسمس_كمدس_هسم_فرّغ_وس_ملف_ور_نص": "hsms.cmds.hsm_dump_us.file_or_string",
    "هسمس_كمدس_هسم_فرّغ_وس_مين": "hsms.cmds.hsm_dump_us.main",
    "هسمس_كمدس_هسم_فرّغ_وس_هسمس_فرّغ_وس": "hsms.cmds.hsm_dump_us.hsms_dump_us",
    "هسمس_كمدس_هسمبك_مين": "hsms.cmds.hsmpk.main",
    "هسمس_كمدس_هسمجين_مين": "hsms.cmds.hsmgen.main",
    "هسمس_كمدس_هسمس_إنشاء_بارسير": "hsms.cmds.hsms.create_parser",
    "هسمس_كمدس_هسمس_إنشاء_ونسيجنيد_سبيند_بيبيلين": "hsms.cmds.hsms.create_unsigned_spend_pipeline",
    "هسمس_كمدس_هسمس_ادريس_فور_بوزل_هاش": "hsms.cmds.hsms.address_for_puzzle_hash",
    "هسمس_كمدس_هسمس_بارس_بريفات_مفتاح_ملف": "hsms.cmds.hsms.parse_private_key_file",
    "هسمس_كمدس_هسمس_تشيك_وك": "hsms.cmds.hsms.check_ok",
    "هسمس_كمدس_هسمس_ريبلاك_ويث_جبج_بيب": "hsms.cmds.hsms.replace_with_gpg_pipe",
    "هسمس_كمدس_هسمس_سوماريز_ونسيجنيد_سبيند": "hsms.cmds.hsms.summarize_unsigned_spend",
    "هسمس_كمدس_هسمس_مين": "hsms.cmds.hsms.main",
    "هسمس_كمدس_هسمس_هسمس": "hsms.cmds.hsms.hsms",
    "هسمس_كمدس_هسمس_ونسيجنيد_سبيند_فروم_بلوب": "hsms.cmds.hsms.unsigned_spend_from_blob",
    "هسمس_كمدس_هسمويزارد_إنشاء_بارسير": "hsms.cmds.hsmwizard.create_parser",
    "هسمس_كمدس_هسمويزارد_انتظار_فور_وسب_ماونت": "hsms.cmds.hsmwizard.wait_for_usb_mount",
    "هسمس_كمدس_هسمويزارد_جينيرات_سيكريت": "hsms.cmds.hsmwizard.generate_secret",
    "هسمس_كمدس_هسمويزارد_مين": "hsms.cmds.hsmwizard.main",
    "هسمس_كمدس_هسميرج_إنشاء_بارسير": "hsms.cmds.hsmmerge.create_parser",
    "هسمس_كمدس_هسميرج_إنشاء_سبيند_بوندل": "hsms.cmds.hsmmerge.create_spend_bundle",
    "هسمس_كمدس_هسميرج_ملف_ور_نص": "hsms.cmds.hsmmerge.file_or_string",
    "هسمس_كمدس_هسميرج_مين": "hsms.cmds.hsmmerge.main",
    "هسمس_كمدس_هسميرج_هسمسميرج": "hsms.cmds.hsmmerge.hsmsmerge",
    "هسمس_كور_سيجنينج_هينتس_مجموع_هينت": "hsms.core.signing_hints.SumHint",
    "هسمس_كور_سيجنينج_هينتس_مجموع_هينت_فينال_بوبليك_مفتاح": "hsms.core.signing_hints.SumHint.final_public_key",
    "هسمس_كور_سيجنينج_هينتس_مسار_هينت": "hsms.core.signing_hints.PathHint",
    "هسمس_كور_سيجنينج_هينتس_مسار_هينت_بوبليك_مفتاح": "hsms.core.signing_hints.PathHint.public_key",
    "هسمس_كور_ونسيجنيد_سبيند_إلى_ستوراج": "hsms.core.unsigned_spend.to_storage",
    "هسمس_كور_ونسيجنيد_سبيند_سيجناتور_معلومات": "hsms.core.unsigned_spend.SignatureInfo",
    "هسمس_كور_ونسيجنيد_سبيند_فروم_ستوراج": "hsms.core.unsigned_spend.from_storage",
    "هسمس_كور_ونسيجنيد_سبيند_ونسيجنيد_سبيند": "hsms.core.unsigned_spend.UnsignedSpend",
    "هسمس_كور_ونسيجنيد_سبيند_ونسيجنيد_سبيند_فروم_بايتات": "hsms.core.unsigned_spend.UnsignedSpend.from_bytes",
    "هسمس_كونسينسوس_كونديتيونس_كونديتيونس_حسب_وبكود": "hsms.consensus.conditions.conditions_by_opcode",
    "هسمس_وتيل_بيت_تشونكس_إنشاء_تشونكس_فور_بلوب": "hsms.util.byte_chunks.create_chunks_for_blob",
    "هسمس_وتيل_بيت_تشونكس_بلوب_فور_تشونكس": "hsms.util.byte_chunks.blob_for_chunks",
    "هسمس_وتيل_بيت_تشونكس_بلوب_فور_زليب_تشونكس": "hsms.util.byte_chunks.blob_for_zlib_chunks",
    "هسمس_وتيل_بيت_تشونكس_تشونكس_فور_زليب_بلوب": "hsms.util.byte_chunks.chunks_for_zlib_blob",
    "هسمس_وتيل_بيت_تشونكس_مقطع_اسيمبلير": "hsms.util.byte_chunks.ChunkAssembler",
    "هسمس_وتيل_بيت_تشونكس_مقطع_اسيمبلير_أضف_مقطع": "hsms.util.byte_chunks.ChunkAssembler.add_chunk",
    "هسمس_وتيل_بيت_تشونكس_مقطع_اسيمبلير_اسيمبل": "hsms.util.byte_chunks.ChunkAssembler.assemble",
    "هسمس_وتيل_بيت_تشونكس_مقطع_اسيمبلير_ستاتوس": "hsms.util.byte_chunks.ChunkAssembler.status",
    "هسمس_وتيل_بيت_تشونكس_مقطع_اسيمبلير_هل_اسيمبليد": "hsms.util.byte_chunks.ChunkAssembler.is_assembled",
    "هسمس_وتيل_بيت_تشونكس_وبتيمال_مقطع_حجم_فور_أقصى_مقطع_حجم": "hsms.util.byte_chunks.optimal_chunk_size_for_max_chunk_size",
    "هسمس_وتيل_قرينت_ينكودينج_ا_2_ب_قرينت": "hsms.util.qrint_encoding.a2b_qrint",
    "هسمس_وتيل_قرينت_ينكودينج_ا_2_ب_قرينت_بيلود": "hsms.util.qrint_encoding.a2b_qrint_payload",
    "هسمس_وتيل_قرينت_ينكودينج_ب_2_ا_قرينت": "hsms.util.qrint_encoding.b2a_qrint",
    "هسمس_وتيل_قرينت_ينكودينج_ب_2_ا_قرينت_بيلود": "hsms.util.qrint_encoding.b2a_qrint_payload",
    "هسمس_وتيل_نوع_تري_نوع_تري": "hsms.util.type_tree.TypeTree",
}

HSMS_CONSTS = {
    "هسمس_بروسيس_سيجن_AGG_SIG_ME": "hsms.process.sign.AGG_SIG_ME",
    "هسمس_بروسيس_سيجن_AGG_SIG_ونساف": "hsms.process.sign.AGG_SIG_UNSAFE",
    "هسمس_بروسيس_سيجن_MAX_COST": "hsms.process.sign.MAX_COST",
    "هسمس_ديبوج_ديبوج_سبيند_بوندل_AGG_SIG_ME_اديتيونال_DATA": "hsms.debug.debug_spend_bundle.AGG_SIG_ME_ADDITIONAL_DATA",
    "هسمس_ديبوج_ديبوج_سبيند_بوندل_MAX_COST": "hsms.debug.debug_spend_bundle.MAX_COST",
    "هسمس_كلفم_ديساسم_برينتابل": "hsms.clvm.disasm.PRINTABLE",
    "هسمس_كمدس_بوسير_جين_افتراضي_بارينت_COIN_ID": "hsms.cmds.poser_gen.DEFAULT_PARENT_COIN_ID",
    "هسمس_كمدس_بوسير_جين_ديسكريبتيون": "hsms.cmds.poser_gen.DESCRIPTION",
    "هسمس_كمدس_بوسير_جين_يبيلوج": "hsms.cmds.poser_gen.EPILOG",
    "هسمس_كمدس_بوسير_فيريفي_افتراضي_بارينت_COIN_ID": "hsms.cmds.poser_verify.DEFAULT_PARENT_COIN_ID",
    "هسمس_كمدس_بوسير_فيريفي_ديسكريبتيون": "hsms.cmds.poser_verify.DESCRIPTION",
    "هسمس_كمدس_بوسير_فيريفي_يبيلوج": "hsms.cmds.poser_verify.EPILOG",
    "هسمس_كمدس_هسم_تيست_سبيند_إنشاء_COIN": "hsms.cmds.hsm_test_spend.CREATE_COIN",
    "هسمس_كمدس_هسم_تيست_سبيند_افتراضي_هيدين_بوزل_HASH": "hsms.cmds.hsm_test_spend.DEFAULT_HIDDEN_PUZZLE_HASH",
    "هسمس_كمدس_هسم_تيست_سبيند_مينيت_AGG_SIG_ME_اديتيونال_DATA": "hsms.cmds.hsm_test_spend.MAINNET_AGG_SIG_ME_ADDITIONAL_DATA",
}

IMPORT_MODULES = ['hsms', 'hsms.clvm.disasm', 'hsms.clvm_serde', 'hsms.cmds.hsm_dump_sb', 'hsms.cmds.hsm_dump_us', 'hsms.cmds.hsm_test_spend', 'hsms.cmds.hsmgen', 'hsms.cmds.hsmmerge', 'hsms.cmds.hsmpk', 'hsms.cmds.hsms', 'hsms.cmds.hsmwizard', 'hsms.cmds.poser_gen', 'hsms.cmds.poser_verify', 'hsms.cmds.qrint', 'hsms.consensus.conditions', 'hsms.core.signing_hints', 'hsms.core.unsigned_spend', 'hsms.debug.debug_spend_bundle', 'hsms.process.sign', 'hsms.util.byte_chunks', 'hsms.util.qrint_encoding', 'hsms.util.type_tree']
IMPORT_CHECK = r"(?<![\w.])(?:hsms)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HSMS_HELP = [
    "# hsms - مكتبة hsms للغة APL",
]

_HSMS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hsms_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HSMS_CONSTS:
        return HSMS_CONSTS[word]
    if word in HSMS_FUNCS:
        return HSMS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HSMS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HSMS_TOKEN.sub(_hsms_replace, text)

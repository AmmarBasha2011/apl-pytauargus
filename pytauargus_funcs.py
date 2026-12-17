"""مولّد تلقائياً — مكتبة pytauargus لـ APL.

مكتبة pytauargus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytauargus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTAUARGUS_FUNCS = {
    "بيتاوارجوس_ارب_ابريوري_باتش": "pytauargus.arb.apriori_batch",
    "بيتاوارجوس_ارب_ارب_خطأ": "pytauargus.arb.ArbError",
    "بيتاوارجوس_ارب_سبيسيف_سافيتي": "pytauargus.arb.specif_safety",
    "بيتاوارجوس_ارب_سوبر_وريتيتابل": "pytauargus.arb.suppr_writetable",
    "بيتاوارجوس_ارب_ميكرو_ارب": "pytauargus.arb.micro_arb",
    "بيتاوارجوس_ارب_نورم_ابريوري_بارامس": "pytauargus.arb.norm_apriori_params",
    "بيتاوارجوس_باتش_ابريوري": "pytauargus.batch.Apriory",
    "بيتاوارجوس_باتش_افتح_تابل_بيانات": "pytauargus.batch.OpenTableData",
    "بيتاوارجوس_باتش_افتح_ميتاداتا": "pytauargus.batch.OpenMetadata",
    "بيتاوارجوس_باتش_افتح_ميكروداتا": "pytauargus.batch.OpenMicrodata",
    "بيتاوارجوس_باتش_اقرأ_تابل": "pytauargus.batch.ReadTable",
    "بيتاوارجوس_باتش_اقرأ_ميكروداتا": "pytauargus.batch.ReadMicrodata",
    "بيتاوارجوس_باتش_اكتب_تابل": "pytauargus.batch.WriteTable",
    "بيتاوارجوس_باتش_امسح": "pytauargus.batch.Clear",
    "بيتاوارجوس_باتش_انكو": "pytauargus.batch.Anco",
    "بيتاوارجوس_باتش_باتش_خطأ": "pytauargus.batch.BatchError",
    "بيتاوارجوس_باتش_بارس_باتش": "pytauargus.batch.parse_batch",
    "بيتاوارجوس_باتش_توكينيزير": "pytauargus.batch.Tokenizer",
    "بيتاوارجوس_باتش_توكينيزير_أغلق": "pytauargus.batch.Tokenizer.close",
    "بيتاوارجوس_باتش_توكينيزير_التالي_توكين": "pytauargus.batch.Tokenizer.next_token",
    "بيتاوارجوس_باتش_توكينيزير_التالي_حرف": "pytauargus.batch.Tokenizer.next_char",
    "بيتاوارجوس_باتش_توكينيزير_التالي_سطر": "pytauargus.batch.Tokenizer.next_line",
    "بيتاوارجوس_باتش_توكينيزير_التالي_فيلد": "pytauargus.batch.Tokenizer.next_field",
    "بيتاوارجوس_باتش_توكينيزير_امسح_سطر": "pytauargus.batch.Tokenizer.clear_line",
    "بيتاوارجوس_باتش_توكينيزير_تيست_التالي_حرف": "pytauargus.batch.Tokenizer.test_next_char",
    "بيتاوارجوس_باتش_توكينيزير_جلب_سطر": "pytauargus.batch.Tokenizer.get_line",
    "بيتاوارجوس_باتش_جو_ينتيراكتيف": "pytauargus.batch.GoInteractive",
    "بيتاوارجوس_باتش_ريكود": "pytauargus.batch.Recode",
    "بيتاوارجوس_باتش_سافيتي_رول": "pytauargus.batch.SafetyRule",
    "بيتاوارجوس_باتش_سبيسيفي_تابل": "pytauargus.batch.SpecifyTable",
    "بيتاوارجوس_باتش_سوبريس": "pytauargus.batch.Suppress",
    "بيتاوارجوس_باتش_سولفير": "pytauargus.batch.Solver",
    "بيتاوارجوس_باتش_فيرسيون_معلومات": "pytauargus.batch.VersionInfo",
    "بيتاوارجوس_باتش_كوفير": "pytauargus.batch.Cover",
    "بيتاوارجوس_باتش_لوجبوك": "pytauargus.batch.Logbook",
    "بيتاوارجوس_داتافرام_إلى_ميكروداتا": "pytauargus.dataframe.to_microdata",
    "بيتاوارجوس_داتافرام_فرام_ليب": "pytauargus.dataframe.frame_lib",
    "بيتاوارجوس_داتافرام_ماك_فرام": "pytauargus.dataframe.make_frame",
    "بيتاوارجوس_داتافرام_يملك_فرام_ليب": "pytauargus.dataframe.has_frame_lib",
    "بيتاوارجوس_ردا_اكتب_ردا": "pytauargus.rda.write_rda",
    "بيتاوارجوس_ردا_اكتب_ردا_1_فار": "pytauargus.rda.write_rda_1var",
    "بيتاوارجوس_ردا_ردا_نص": "pytauargus.rda.rda_text",
    "بيتاوارجوس_كلي_بويلد_بارسير": "pytauargus.cli.build_parser",
    "بيتاوارجوس_كلي_كمد_ابريوري": "pytauargus.cli.cmd_apriori",
    "بيتاوارجوس_كلي_كمد_اوديت": "pytauargus.cli.cmd_audit",
    "بيتاوارجوس_كلي_كمد_بروتيكت": "pytauargus.cli.cmd_protect",
    "بيتاوارجوس_كلي_كمد_تابليس": "pytauargus.cli.cmd_tables",
    "بيتاوارجوس_كلي_كمد_راوند": "pytauargus.cli.cmd_round",
    "بيتاوارجوس_كلي_كمد_ساف": "pytauargus.cli.cmd_save",
    "بيتاوارجوس_كلي_كمد_سبيسيفي": "pytauargus.cli.cmd_specify",
    "بيتاوارجوس_كلي_كمد_سوبريس": "pytauargus.cli.cmd_suppress",
    "بيتاوارجوس_كلي_كمد_شغّل": "pytauargus.cli.cmd_run",
    "بيتاوارجوس_كلي_كمد_فيرسيون": "pytauargus.cli.cmd_version",
    "بيتاوارجوس_كلي_كمد_كومبوت": "pytauargus.cli.cmd_compute",
    "بيتاوارجوس_كلي_كمد_يكسبلور": "pytauargus.cli.cmd_explore",
    "بيتاوارجوس_كلي_مين": "pytauargus.cli.main",
    "بيتاوارجوس_كلي_يكسيت_كود_فور": "pytauargus.cli.exit_code_for",
    "بيتاوارجوس_ميكرو_اكتب_ردا": "pytauargus.micro.write_rda",
    "بيتاوارجوس_ميكرو_اكتب_ردا_1_فار": "pytauargus.micro.write_rda_1var",
    "بيتاوارجوس_ميكرو_اكتب_فوف": "pytauargus.micro.write_fwf",
    "بيتاوارجوس_ميكرو_ميكرو_اسك_ردا": "pytauargus.micro.micro_asc_rda",
    "بيتاوارجوس_نتيجة_بارس_سيمبل_تاب": "pytauargus.result.parse_simple_tab",
    "بيتاوارجوس_نتيجة_تابل_نتيجة": "pytauargus.result.TableResult",
    "بيتاوارجوس_نتيجة_تابل_نتيجة_إلى_باركويت": "pytauargus.result.TableResult.to_parquet",
    "بيتاوارجوس_نتيجة_تابل_نتيجة_داتافرام": "pytauargus.result.TableResult.dataframe",
    "بيتاوارجوس_نتيجة_تابل_نتيجة_ريسون": "pytauargus.result.TableResult.reason",
    "بيتاوارجوس_نتيجة_تابل_نتيجة_ساف": "pytauargus.result.TableResult.safe",
    "بيتاوارجوس_نتيجة_تابل_نتيجة_ستاتوس": "pytauargus.result.TableResult.status",
    "بيتاوارجوس_نتيجة_تابل_نتيجة_ستاتوسيس": "pytauargus.result.TableResult.statuses",
    "بيتاوارجوس_نتيجة_تابل_نتيجة_فروم_روس": "pytauargus.result.TableResult.from_rows",
    "بيتاوارجوس_نتيجة_تابل_نتيجة_ونساف": "pytauargus.result.TableResult.unsafe",
    "بيتاوارجوس_هرك_اكتب_هرك": "pytauargus.hrc.write_hrc",
    "بيتاوارجوس_هرك_بروف_قائمة": "pytauargus.hrc.prof_list",
    "بيتاوارجوس_هرك_تشيك_تسلسل_بروف": "pytauargus.hrc.check_seq_prof",
    "بيتاوارجوس_هرك_دف_هيرليفيلس": "pytauargus.hrc.df_hierlevels",
    "بيتاوارجوس_هرك_سوبليفيلس": "pytauargus.hrc.sublevels",
    "بيتاوارجوس_هرك_فولوينج_دوب": "pytauargus.hrc.following_dup",
    "بيتاوارجوس_هرك_فيل_نا_هرك": "pytauargus.hrc.fill_na_hrc",
    "بيتاوارجوس_هرك_نورماليس_هرك": "pytauargus.hrc.normalise_hrc",
    "بيتاوارجوس_هرك_هرك_خطأ": "pytauargus.hrc.HrcError",
    "بيتاوارجوس_هرك_هرك_قائمة": "pytauargus.hrc.hrc_list",
    "بيتاوارجوس_هرك_هل_هرك": "pytauargus.hrc.is_hrc",
    "بيتاوارجوس_هرك_يمبريكوي": "pytauargus.hrc.imbrique",
    "بيتاوارجوس_وتيل_دف_بارام_ديفاوت": "pytauargus.util.df_param_defaut",
    "بيتاوارجوس_وتيل_سيت": "pytauargus.util.cite",
    "بيتاوارجوس_وتيل_فولوينج_دوب": "pytauargus.util.following_dup",
    "بيتاوارجوس_وتيل_نورم_مسار": "pytauargus.util.norm_path",
    "بيتاوارجوس_ينجين_اوديت_خطأ": "pytauargus.engine.AuditError",
    "بيتاوارجوس_ينجين_بارس_ردا": "pytauargus.engine.parse_rda",
    "بيتاوارجوس_ينجين_بارس_ردا_تابل": "pytauargus.engine.parse_rda_table",
    "بيتاوارجوس_ينجين_تاو_ارجوس_ناتيف_خطأ": "pytauargus.engine.TauArgusNativeError",
    "بيتاوارجوس_ينجين_ريكود_معلومات": "pytauargus.engine.RecodeInfo",
    "بيتاوارجوس_ينجين_سافيتي_رول_ضبط": "pytauargus.engine.SafetyRuleSet",
    "بيتاوارجوس_ينجين_سافيتي_رول_ضبط_فروم_روليس": "pytauargus.engine.SafetyRuleSet.from_rules",
    "بيتاوارجوس_ينجين_سولفير_خطأ": "pytauargus.engine.SolverError",
    "بيتاوارجوس_ينجين_شغّل_باتش": "pytauargus.engine.run_batch",
    "بيتاوارجوس_ينجين_فاريابل": "pytauargus.engine.Variable",
    "بيتاوارجوس_ينجين_فاريابل_جلب_إجمالي_كود": "pytauargus.engine.Variable.get_total_code",
    "بيتاوارجوس_ينجين_فاريابل_حشو_كود": "pytauargus.engine.Variable.pad_code",
    "بيتاوارجوس_ينجين_فاريابل_ن_ميسينجس": "pytauargus.engine.Variable.n_missings",
    "بيتاوارجوس_ينجين_فاريابل_نورماليس_كود": "pytauargus.engine.Variable.normalise_code",
    "بيتاوارجوس_ينجين_فاريابل_هل_إجمالي_كود": "pytauargus.engine.Variable.is_total_code",
    "بيتاوارجوس_ينجين_فاريابل_هل_ميسينج": "pytauargus.engine.Variable.is_missing",
    "بيتاوارجوس_ينجين_ميتاداتا": "pytauargus.engine.Metadata",
    "بيتاوارجوس_ينجين_ميتاداتا_جد": "pytauargus.engine.Metadata.find",
    "بيتاوارجوس_ينجين_ميتاداتا_فهرس_من": "pytauargus.engine.Metadata.index_of",
    "بيتاوارجوس_ينجين_ميتاداتا_يحتوي": "pytauargus.engine.Metadata.contains",
    "بيتاوارجوس_ينجين_ينجين": "pytauargus.engine.Engine",
    "بيتاوارجوس_ينجين_ينجين_ابلي_ابريوري": "pytauargus.engine.Engine.apply_apriori",
    "بيتاوارجوس_ينجين_ينجين_افتح_تابل_بيانات": "pytauargus.engine.Engine.open_table_data",
    "بيتاوارجوس_ينجين_ينجين_افتح_ميكروداتا": "pytauargus.engine.Engine.open_microdata",
    "بيتاوارجوس_ينجين_ينجين_اقرأ_تابل": "pytauargus.engine.Engine.read_table",
    "بيتاوارجوس_ينجين_ينجين_اقرأ_ميكروداتا": "pytauargus.engine.Engine.read_microdata",
    "بيتاوارجوس_ينجين_ينجين_اكتب_تابل": "pytauargus.engine.Engine.write_table",
    "بيتاوارجوس_ينجين_ينجين_اكتب_ينتيرميديات_تابل": "pytauargus.engine.Engine.write_intermediate_table",
    "بيتاوارجوس_ينجين_ينجين_اوديت": "pytauargus.engine.Engine.audit",
    "بيتاوارجوس_ينجين_ينجين_تابل_سيل_ستاتوسيس": "pytauargus.engine.Engine.table_cell_statuses",
    "بيتاوارجوس_ينجين_ينجين_ريكود": "pytauargus.engine.Engine.recode",
    "بيتاوارجوس_ينجين_ينجين_سبيسيفي_تابل": "pytauargus.engine.Engine.specify_table",
    "بيتاوارجوس_ينجين_ينجين_سوبريس": "pytauargus.engine.Engine.suppress",
    "بيتاوارجوس_ينجين_ينجين_شغّل_باتش": "pytauargus.engine.Engine.run_batch",
}

PYTAUARGUS_CONSTS = {
    "بيتاوارجوس_باتش_ستاتوس_DATA": "pytauargus.batch.STATUS_DATA",
    "بيتاوارجوس_باتش_ستاتوس_META": "pytauargus.batch.STATUS_META",
    "بيتاوارجوس_باتش_ستاتوس_START": "pytauargus.batch.STATUS_START",
    "بيتاوارجوس_باتش_ستاتوس_سافيتي": "pytauargus.batch.STATUS_SAFETY",
    "بيتاوارجوس_باتش_ستاتوس_سبيسيفي": "pytauargus.batch.STATUS_SPECIFY",
    "بيتاوارجوس_نتيجة_ST_EMPTY": "pytauargus.result.ST_EMPTY",
    "بيتاوارجوس_نتيجة_ST_SAFE": "pytauargus.result.ST_SAFE",
    "بيتاوارجوس_نتيجة_ST_بروتيكتيد": "pytauargus.result.ST_PROTECTED",
    "بيتاوارجوس_نتيجة_ST_سيكونداري": "pytauargus.result.ST_SECONDARY",
    "بيتاوارجوس_نتيجة_ST_ونساف": "pytauargus.result.ST_UNSAFE",
    "بيتاوارجوس_نتيجة_ستاتوس_EMPTY": "pytauargus.result.STATUS_EMPTY",
    "بيتاوارجوس_نتيجة_ستاتوس_EMPTY_نونستروكت": "pytauargus.result.STATUS_EMPTY_NONSTRUCT",
    "بيتاوارجوس_نتيجة_ستاتوس_SAFE": "pytauargus.result.STATUS_SAFE",
    "بيتاوارجوس_نتيجة_ستاتوس_SAFE_مانوال": "pytauargus.result.STATUS_SAFE_MANUAL",
    "بيتاوارجوس_نتيجة_ستاتوس_بروتيكت_مانوال": "pytauargus.result.STATUS_PROTECT_MANUAL",
    "بيتاوارجوس_نتيجة_ستاتوس_سيكونداري_ونساف": "pytauargus.result.STATUS_SECONDARY_UNSAFE",
    "بيتاوارجوس_نتيجة_ستاتوس_سيكونداري_ونساف_مانوال": "pytauargus.result.STATUS_SECONDARY_UNSAFE_MANUAL",
    "بيتاوارجوس_نتيجة_ستاتوس_ونساف_FREQ": "pytauargus.result.STATUS_UNSAFE_FREQ",
    "بيتاوارجوس_نتيجة_ستاتوس_ونساف_PEEP": "pytauargus.result.STATUS_UNSAFE_PEEP",
    "بيتاوارجوس_نتيجة_ستاتوس_ونساف_RULE": "pytauargus.result.STATUS_UNSAFE_RULE",
    "بيتاوارجوس_نتيجة_ستاتوس_ونساف_ZERO": "pytauargus.result.STATUS_UNSAFE_ZERO",
    "بيتاوارجوس_نتيجة_ستاتوس_ونساف_سينجليتون": "pytauargus.result.STATUS_UNSAFE_SINGLETON",
    "بيتاوارجوس_نتيجة_ستاتوس_ونساف_سينجليتون_مانوال": "pytauargus.result.STATUS_UNSAFE_SINGLETON_MANUAL",
    "بيتاوارجوس_نتيجة_ستاتوس_ونساف_مانوال": "pytauargus.result.STATUS_UNSAFE_MANUAL",
    "بيتاوارجوس_ينجين_CS_EMPTY": "pytauargus.engine.CS_EMPTY",
    "بيتاوارجوس_ينجين_CS_EMPTY_نونستروكت": "pytauargus.engine.CS_EMPTY_NONSTRUCT",
    "بيتاوارجوس_ينجين_CS_SAFE": "pytauargus.engine.CS_SAFE",
    "بيتاوارجوس_ينجين_CS_SAFE_مانوال": "pytauargus.engine.CS_SAFE_MANUAL",
    "بيتاوارجوس_ينجين_CS_بروتيكت_مانوال": "pytauargus.engine.CS_PROTECT_MANUAL",
    "بيتاوارجوس_ينجين_CS_سيكونداري_ونساف": "pytauargus.engine.CS_SECONDARY_UNSAFE",
    "بيتاوارجوس_ينجين_CS_سيكونداري_ونساف_مانوال": "pytauargus.engine.CS_SECONDARY_UNSAFE_MANUAL",
    "بيتاوارجوس_ينجين_CS_ونساف_RULE": "pytauargus.engine.CS_UNSAFE_RULE",
    "بيتاوارجوس_ينجين_CS_ونساف_مانوال": "pytauargus.engine.CS_UNSAFE_MANUAL",
    "بيتاوارجوس_ينجين_CS_ونكنون": "pytauargus.engine.CS_UNKNOWN",
}

IMPORT_MODULES = ['pytauargus', 'pytauargus.arb', 'pytauargus.batch', 'pytauargus.cli', 'pytauargus.dataframe', 'pytauargus.engine', 'pytauargus.hrc', 'pytauargus.micro', 'pytauargus.protect', 'pytauargus.rda', 'pytauargus.result', 'pytauargus.util']
IMPORT_CHECK = r"(?<![\w.])(?:pytauargus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTAUARGUS_HELP = [
    "# pytauargus - مكتبة pytauargus للغة APL",
]

_PYTAUARGUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytauargus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTAUARGUS_CONSTS:
        return PYTAUARGUS_CONSTS[word]
    if word in PYTAUARGUS_FUNCS:
        return PYTAUARGUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTAUARGUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTAUARGUS_TOKEN.sub(_pytauargus_replace, text)

"""مولّد تلقائياً — مكتبة biosynth_emg لـ APL.

مكتبة biosynth_emg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية biosynth_emg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BIOSYNTH_EMG_FUNCS = {
    "بيوسينث_يمج_بيوميتشانيكال_بيوميتشانيكال_لير": "biosynth_emg.biomechanical.BiomechanicalLayer",
    "بيوسينث_يمج_بيوميتشانيكال_بيوميتشانيكال_لير_جينيرات_موتور_ونيت_سبيكيس": "biosynth_emg.biomechanical.BiomechanicalLayer.generate_motor_unit_spikes",
    "بيوسينث_يمج_بيوميتشانيكال_بيوميتشانيكال_لير_سيمولات_موسكل_ديناميكس": "biosynth_emg.biomechanical.BiomechanicalLayer.simulate_muscle_dynamics",
    "بيوسينث_يمج_بيوميتشانيكال_بيوميتشانيكال_لير_هيل_فورك_طول_فيلوسيتي": "biosynth_emg.biomechanical.BiomechanicalLayer.hill_force_length_velocity",
    "بيوسينث_يمج_جينيراتور_بيو_سينث_جينيراتور": "biosynth_emg.generator.BioSynthGenerator",
    "بيوسينث_يمج_جينيراتور_بيو_سينث_جينيراتور_بينتشمارك_بيرفورمانك": "biosynth_emg.generator.BioSynthGenerator.benchmark_performance",
    "بيوسينث_يمج_جينيراتور_بيو_سينث_جينيراتور_جينيرات_داتاسيت": "biosynth_emg.generator.BioSynthGenerator.generate_dataset",
    "بيوسينث_يمج_جينيراتور_بيو_سينث_جينيراتور_جينيرات_سينجل_عينة": "biosynth_emg.generator.BioSynthGenerator.generate_single_sample",
    "بيوسينث_يمج_فاليداتيون_سبيكترال_فاليداتور": "biosynth_emg.validation.SpectralValidator",
    "بيوسينث_يمج_فاليداتيون_سبيكترال_فاليداتور_اناليز_سينجل_سيجنال": "biosynth_emg.validation.SpectralValidator.analyze_single_signal",
    "بيوسينث_يمج_فاليداتيون_سبيكترال_فاليداتور_بلوت_سبيكتروم_كومباريسون": "biosynth_emg.validation.SpectralValidator.plot_spectrum_comparison",
    "بيوسينث_يمج_فاليداتيون_سبيكترال_فاليداتور_جينيرات_فاليداتيون_ريبورت": "biosynth_emg.validation.SpectralValidator.generate_validation_report",
    "بيوسينث_يمج_فاليداتيون_سبيكترال_فاليداتور_فاليدات_داتاسيت": "biosynth_emg.validation.SpectralValidator.validate_dataset",
    "بيوسينث_يمج_يليكتريكال_يليكتريكال_لير": "biosynth_emg.electrical.ElectricalLayer",
    "بيوسينث_يمج_يليكتريكال_يليكتريكال_لير_أضف_ريليستيك_نويس": "biosynth_emg.electrical.ElectricalLayer.add_realistic_noise",
    "بيوسينث_يمج_يليكتريكال_يليكتريكال_لير_بروباجات_إلى_يليكتروديس": "biosynth_emg.electrical.ElectricalLayer.propagate_to_electrodes",
    "بيوسينث_يمج_يليكتريكال_يليكتريكال_لير_تيسوي_صفّي": "biosynth_emg.electrical.ElectricalLayer.tissue_filter",
    "بيوسينث_يمج_يليكتريكال_يليكتريكال_لير_جينيرات_يمج_سيجنالس": "biosynth_emg.electrical.ElectricalLayer.generate_emg_signals",
    "بيوسينث_يمج_يليكتريكال_يليكتريكال_لير_هيرميت_مواب": "biosynth_emg.electrical.ElectricalLayer.hermite_muap",
}

BIOSYNTH_EMG_CONSTS = {
}

IMPORT_MODULES = ['biosynth_emg', 'biosynth_emg.biomechanical', 'biosynth_emg.electrical', 'biosynth_emg.generator', 'biosynth_emg.validation']
IMPORT_CHECK = r"(?<![\w.])(?:biosynth_emg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BIOSYNTH_EMG_HELP = [
    "# biosynth_emg - مكتبة biosynth_emg للغة APL",
]

_BIOSYNTH_EMG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _biosynth_emg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BIOSYNTH_EMG_CONSTS:
        return BIOSYNTH_EMG_CONSTS[word]
    if word in BIOSYNTH_EMG_FUNCS:
        return BIOSYNTH_EMG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BIOSYNTH_EMG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BIOSYNTH_EMG_TOKEN.sub(_biosynth_emg_replace, text)

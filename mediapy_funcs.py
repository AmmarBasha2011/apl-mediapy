"""مولّد تلقائياً — مكتبة mediapy لـ APL.

مكتبة mediapy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mediapy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MEDIAPY_FUNCS = {
    "ميديابي_إلى_رجب": "mediapy.to_rgb",
    "ميديابي_إلى_عشري_01": "mediapy.to_float01",
    "ميديابي_إلى_نوع": "mediapy.to_type",
    "ميديابي_إلى_وينت_8": "mediapy.to_uint8",
    "ميديابي_اقرأ_فيديو": "mediapy.read_video",
    "ميديابي_اقرأ_كونتينتس": "mediapy.read_contents",
    "ميديابي_اقرأ_يماج": "mediapy.read_image",
    "ميديابي_اكتب_فيديو": "mediapy.write_video",
    "ميديابي_اكتب_يماج": "mediapy.write_image",
    "ميديابي_ديكومبريس_فيديو": "mediapy.decompress_video",
    "ميديابي_ديكومبريس_يماج": "mediapy.decompress_image",
    "ميديابي_رجب_فروم_يكبكر": "mediapy.rgb_from_ycbcr",
    "ميديابي_رجب_فروم_يوف": "mediapy.rgb_from_yuv",
    "ميديابي_ريسيز_فيديو": "mediapy.resize_video",
    "ميديابي_ريسيز_يماج": "mediapy.resize_image",
    "ميديابي_شو_فيديو": "mediapy.show_video",
    "ميديابي_شو_فيديوس": "mediapy.show_videos",
    "ميديابي_شو_يماج": "mediapy.show_image",
    "ميديابي_شو_يماجيس": "mediapy.show_images",
    "ميديابي_ضبط_أقصى_اوتبوت_هيغت": "mediapy.set_max_output_height",
    "ميديابي_ضبط_اوتبوت_هيغت": "mediapy.set_output_height",
    "ميديابي_ضبط_شو_ساف_دير": "mediapy.set_show_save_dir",
    "ميديابي_ضبط_فمبيج": "mediapy.set_ffmpeg",
    "ميديابي_فيديو_ريدير": "mediapy.VideoReader",
    "ميديابي_فيديو_ريدير_أغلق": "mediapy.VideoReader.close",
    "ميديابي_فيديو_ريدير_اقرأ": "mediapy.VideoReader.read",
    "ميديابي_فيديو_ميتاداتا": "mediapy.VideoMetadata",
    "ميديابي_فيديو_هل_افيلابل": "mediapy.video_is_available",
    "ميديابي_فيديو_وريتير": "mediapy.VideoWriter",
    "ميديابي_فيديو_وريتير_أضف_يماج": "mediapy.VideoWriter.add_image",
    "ميديابي_فيديو_وريتير_أغلق": "mediapy.VideoWriter.close",
    "ميديابي_كولور_رامب": "mediapy.color_ramp",
    "ميديابي_كومبار_يماجيس": "mediapy.compare_images",
    "ميديابي_كومبريس_فيديو": "mediapy.compress_video",
    "ميديابي_كومبريس_يماج": "mediapy.compress_image",
    "ميديابي_موفينج_سيركل": "mediapy.moving_circle",
    "ميديابي_هتمل_فروم_كومبريسيد_فيديو": "mediapy.html_from_compressed_video",
    "ميديابي_هتمل_فروم_كومبريسيد_يماج": "mediapy.html_from_compressed_image",
    "ميديابي_يكبكر_فروم_رجب": "mediapy.ycbcr_from_rgb",
    "ميديابي_يوف_فروم_رجب": "mediapy.yuv_from_rgb",
}

MEDIAPY_CONSTS = {
}

IMPORT_MODULES = ['mediapy']
IMPORT_CHECK = r"(?<![\w.])(?:mediapy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MEDIAPY_HELP = [
    "# mediapy - مكتبة mediapy للغة APL",
]

_MEDIAPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mediapy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MEDIAPY_CONSTS:
        return MEDIAPY_CONSTS[word]
    if word in MEDIAPY_FUNCS:
        return MEDIAPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MEDIAPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MEDIAPY_TOKEN.sub(_mediapy_replace, text)

"""مولّد تلقائياً — مكتبة kogi_canvas لـ APL.

مكتبة kogi_canvas للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kogi_canvas، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KOGI_CANVAS_FUNCS = {
    "كوجي_كانفاس_بيكانفاس_MP4": "kogi_canvas.pycanvas.MP4",
    "كوجي_كانفاس_بيكانفاس_إلى_بيانات_URL": "kogi_canvas.pycanvas.toDataURL",
    "كوجي_كانفاس_بيكانفاس_جديد_كونتيكست": "kogi_canvas.pycanvas.new_context",
    "كوجي_كانفاس_بيكانفاس_دراو_نب": "kogi_canvas.pycanvas.draw_np",
    "كوجي_كانفاس_بيكانفاس_دراو_نب_1_د": "kogi_canvas.pycanvas.draw_np1d",
    "كوجي_كانفاس_بيكانفاس_دراو_نب_2_د": "kogi_canvas.pycanvas.draw_np2d",
    "كوجي_كانفاس_بيكانفاس_ساف": "kogi_canvas.pycanvas.safe",
    "كوجي_كانفاس_بيكانفاس_كانفاس": "kogi_canvas.pycanvas.Canvas",
    "كوجي_كانفاس_بيكانفاس_كانفاس_اسم": "kogi_canvas.pycanvas.Canvas.asm",
    "كوجي_كانفاس_بيكانفاس_كانفاس_جلب_كونتيكست": "kogi_canvas.pycanvas.Canvas.getContext",
    "كوجي_كانفاس_بيكانفاس_كانفاس_حمّل_يماج": "kogi_canvas.pycanvas.Canvas.loadImage",
    "كوجي_كانفاس_بيكانفاس_كانفاس_ساف": "kogi_canvas.pycanvas.Canvas.save",
    "كوجي_كانفاس_بيكانفاس_كانفاس_ساف_موفي": "kogi_canvas.pycanvas.Canvas.save_movie",
    "كوجي_كانفاس_بيكانفاس_كانفاس_كليك": "kogi_canvas.pycanvas.Canvas.click",
    "كوجي_كانفاس_بيكانفاس_ماك_جس": "kogi_canvas.pycanvas.make_js",
    "كوجي_كانفاس_بيكانفاس_ماك_هتمل": "kogi_canvas.pycanvas.make_html",
    "كوجي_كانفاس_بيكانفاس_هتمل_يمج": "kogi_canvas.pycanvas.html_img",
    "كوجي_كانفاس_بيكانفاس_وجيت_داتاورل": "kogi_canvas.pycanvas.wget_dataurl",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث": "kogi_canvas.jsmath.JSCompatibleMath",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_أدنى": "kogi_canvas.jsmath.JSCompatibleMath.min",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_أقصى": "kogi_canvas.jsmath.JSCompatibleMath.max",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_ابس": "kogi_canvas.jsmath.JSCompatibleMath.abs",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_اتان": "kogi_canvas.jsmath.JSCompatibleMath.atan",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_اتان_2": "kogi_canvas.jsmath.JSCompatibleMath.atan2",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_اتانه": "kogi_canvas.jsmath.JSCompatibleMath.atanh",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_اسين": "kogi_canvas.jsmath.JSCompatibleMath.asin",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_اسينه": "kogi_canvas.jsmath.JSCompatibleMath.asinh",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_اكوس": "kogi_canvas.jsmath.JSCompatibleMath.acos",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_اكوش": "kogi_canvas.jsmath.JSCompatibleMath.acosh",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_بو": "kogi_canvas.jsmath.JSCompatibleMath.pow",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_تان": "kogi_canvas.jsmath.JSCompatibleMath.tan",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_تانه": "kogi_canvas.jsmath.JSCompatibleMath.tanh",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_ترونك": "kogi_canvas.jsmath.JSCompatibleMath.trunc",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_راوند": "kogi_canvas.jsmath.JSCompatibleMath.round",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_سجل": "kogi_canvas.jsmath.JSCompatibleMath.log",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_سجل_10": "kogi_canvas.jsmath.JSCompatibleMath.log10",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_سجل_1_ب": "kogi_canvas.jsmath.JSCompatibleMath.log1p",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_سجل_2": "kogi_canvas.jsmath.JSCompatibleMath.log2",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_سقرت": "kogi_canvas.jsmath.JSCompatibleMath.sqrt",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_سيجن": "kogi_canvas.jsmath.JSCompatibleMath.sign",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_سيل": "kogi_canvas.jsmath.JSCompatibleMath.ceil",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_سين": "kogi_canvas.jsmath.JSCompatibleMath.sin",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_سينه": "kogi_canvas.jsmath.JSCompatibleMath.sinh",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_عشوائي": "kogi_canvas.jsmath.JSCompatibleMath.random",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_فراوند": "kogi_canvas.jsmath.JSCompatibleMath.fround",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_فلور": "kogi_canvas.jsmath.JSCompatibleMath.floor",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_كبرت": "kogi_canvas.jsmath.JSCompatibleMath.cbrt",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_كلز_32": "kogi_canvas.jsmath.JSCompatibleMath.clz32",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_كوس": "kogi_canvas.jsmath.JSCompatibleMath.cos",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_كوش": "kogi_canvas.jsmath.JSCompatibleMath.cosh",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_هيبوت": "kogi_canvas.jsmath.JSCompatibleMath.hypot",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_يكسب": "kogi_canvas.jsmath.JSCompatibleMath.exp",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_يكسبم_1": "kogi_canvas.jsmath.JSCompatibleMath.expm1",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_يمول": "kogi_canvas.jsmath.JSCompatibleMath.imul",
    "كوجي_كانفاس_كانفاس_MP4": "kogi_canvas.canvas.MP4",
    "كوجي_كانفاس_كانفاس_جديد_كونتيكست": "kogi_canvas.canvas.new_context",
    "كوجي_كانفاس_كانفاس_دراو_نب": "kogi_canvas.canvas.draw_np",
    "كوجي_كانفاس_كانفاس_دراو_نب_1_د": "kogi_canvas.canvas.draw_np1d",
    "كوجي_كانفاس_كانفاس_دراو_نب_2_د": "kogi_canvas.canvas.draw_np2d",
    "كوجي_كانفاس_كانفاس_ساف": "kogi_canvas.canvas.safe",
    "كوجي_كانفاس_كانفاس_كانفاس": "kogi_canvas.canvas.Canvas",
    "كوجي_كانفاس_كانفاس_كانفاس_اسم": "kogi_canvas.canvas.Canvas.asm",
    "كوجي_كانفاس_كانفاس_كانفاس_جلب_كونتيكست": "kogi_canvas.canvas.Canvas.getContext",
    "كوجي_كانفاس_كانفاس_كانفاس_حمّل_يماج": "kogi_canvas.canvas.Canvas.loadImage",
    "كوجي_كانفاس_كانفاس_كانفاس_ساف": "kogi_canvas.canvas.Canvas.save",
    "كوجي_كانفاس_كانفاس_كانفاس_ساف_موفي": "kogi_canvas.canvas.Canvas.save_movie",
    "كوجي_كانفاس_كانفاس_كانفاس_كليك": "kogi_canvas.canvas.Canvas.click",
    "كوجي_كانفاس_كانفاس_ماك_جس": "kogi_canvas.canvas.make_js",
    "كوجي_كانفاس_كانفاس_ماك_هتمل": "kogi_canvas.canvas.make_html",
    "كوجي_كانفاس_كانفاس_هتمل_يمج": "kogi_canvas.canvas.html_img",
    "كوجي_كانفاس_موفيس_إنشاء_فيديو": "kogi_canvas.movies.create_video",
    "كوجي_كانفاس_موفيس_هل_فمبيج_ينستاليد": "kogi_canvas.movies.is_ffmpeg_installed",
    "كوجي_كانفاس_موفيس_ينستال_فمبيج": "kogi_canvas.movies.install_ffmpeg",
    "كوجي_كانفاس_وثيلو_انسخ": "kogi_canvas.othello.copy",
    "كوجي_كانفاس_وثيلو_باندا_AI": "kogi_canvas.othello.PandaAI",
    "كوجي_كانفاس_وثيلو_باندا_AI_بلاك": "kogi_canvas.othello.PandaAI.place",
    "كوجي_كانفاس_وثيلو_باندا_AI_فاك": "kogi_canvas.othello.PandaAI.face",
    "كوجي_كانفاس_وثيلو_بلي_وثيلو": "kogi_canvas.othello.play_othello",
    "كوجي_كانفاس_وثيلو_دراو_بورد": "kogi_canvas.othello.draw_board",
    "كوجي_كانفاس_وثيلو_دراو_بورد_موفيس": "kogi_canvas.othello.draw_board_moves",
    "كوجي_كانفاس_وثيلو_شغّل_وثيلو": "kogi_canvas.othello.run_othello",
    "كوجي_كانفاس_وثيلو_عدد_ستون": "kogi_canvas.othello.count_stone",
    "كوجي_كانفاس_وثيلو_عشوائي_بلاك": "kogi_canvas.othello.random_place",
    "كوجي_كانفاس_وثيلو_كان_بلاك": "kogi_canvas.othello.can_place",
    "كوجي_كانفاس_وثيلو_كان_بلاك_كس_ي": "kogi_canvas.othello.can_place_x_y",
    "كوجي_كانفاس_وثيلو_موف_ستون": "kogi_canvas.othello.move_stone",
    "كوجي_كانفاس_يماجيس_بيانات_ورل": "kogi_canvas.images.data_url",
    "كوجي_كانفاس_يماجيس_حمّل_يماج": "kogi_canvas.images.load_image",
    "كوجي_كانفاس_يماجيس_دونلود_يماج": "kogi_canvas.images.download_image",
    "كوجي_كانفاس_يماجيس_ريسيز_يماج": "kogi_canvas.images.resize_image",
    "كوجي_كانفاس_يماجيس_ملف_إلى_ميم": "kogi_canvas.images.file_to_mime",
}

KOGI_CANVAS_CONSTS = {
    "كوجي_كانفاس_بيكانفاس_ANIME": "kogi_canvas.pycanvas.ANIME",
    "كوجي_كانفاس_بيكانفاس_ANIME_JS": "kogi_canvas.pycanvas.ANIME_JS",
    "كوجي_كانفاس_بيكانفاس_CLICK_JS": "kogi_canvas.pycanvas.CLICK_JS",
    "كوجي_كانفاس_بيكانفاس_DRAW_JS": "kogi_canvas.pycanvas.DRAW_JS",
    "كوجي_كانفاس_بيكانفاس_MOVIE": "kogi_canvas.pycanvas.MOVIE",
    "كوجي_كانفاس_بيكانفاس_MOVIE_JS": "kogi_canvas.pycanvas.MOVIE_JS",
    "كوجي_كانفاس_بيكانفاس_ينستاليد": "kogi_canvas.pycanvas.INSTALLED",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_E": "kogi_canvas.jsmath.JSCompatibleMath.E",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_LN10": "kogi_canvas.jsmath.JSCompatibleMath.LN10",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_LN2": "kogi_canvas.jsmath.JSCompatibleMath.LN2",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_LOG2E": "kogi_canvas.jsmath.JSCompatibleMath.LOG2E",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_PI": "kogi_canvas.jsmath.JSCompatibleMath.PI",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_SQRT1_2": "kogi_canvas.jsmath.JSCompatibleMath.SQRT1_2",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_SQRT2": "kogi_canvas.jsmath.JSCompatibleMath.SQRT2",
    "كوجي_كانفاس_جسماث_JS_كومباتيبل_ماث_لوج10": "kogi_canvas.jsmath.JSCompatibleMath.LOG10E",
    "كوجي_كانفاس_كانفاس_ANIME": "kogi_canvas.canvas.ANIME",
    "كوجي_كانفاس_كانفاس_ANIME_JS": "kogi_canvas.canvas.ANIME_JS",
    "كوجي_كانفاس_كانفاس_CLICK_JS": "kogi_canvas.canvas.CLICK_JS",
    "كوجي_كانفاس_كانفاس_DRAW_JS": "kogi_canvas.canvas.DRAW_JS",
    "كوجي_كانفاس_كانفاس_MOVIE": "kogi_canvas.canvas.MOVIE",
    "كوجي_كانفاس_كانفاس_MOVIE_JS": "kogi_canvas.canvas.MOVIE_JS",
    "كوجي_كانفاس_كانفاس_موفي2_JS": "kogi_canvas.canvas.MOVIE2_JS",
    "كوجي_كانفاس_وثيلو_BLACK": "kogi_canvas.othello.BLACK",
    "كوجي_كانفاس_وثيلو_WHITE": "kogi_canvas.othello.WHITE",
}

IMPORT_MODULES = ['kogi_canvas', 'kogi_canvas.canvas', 'kogi_canvas.images', 'kogi_canvas.jsmath', 'kogi_canvas.movies', 'kogi_canvas.othello', 'kogi_canvas.pycanvas']
IMPORT_CHECK = r"(?<![\w.])(?:kogi_canvas)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KOGI_CANVAS_HELP = [
    "# kogi_canvas - مكتبة kogi_canvas للغة APL",
]

_KOGI_CANVAS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kogi_canvas_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KOGI_CANVAS_CONSTS:
        return KOGI_CANVAS_CONSTS[word]
    if word in KOGI_CANVAS_FUNCS:
        return KOGI_CANVAS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KOGI_CANVAS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KOGI_CANVAS_TOKEN.sub(_kogi_canvas_replace, text)

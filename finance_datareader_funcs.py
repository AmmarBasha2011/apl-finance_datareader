"""مولّد تلقائياً — مكتبة finance_datareader لـ APL.

مكتبة FinanceDataReader للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية FinanceDataReader، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FINANCE_DATAREADER_FUNCS = {
    "فينانك_بيانات_ريدير_بيانات_بيانات_ريدير": "FinanceDataReader.data.DataReader",
    "فينانك_بيانات_ريدير_بيانات_ستوك_ليستينج": "FinanceDataReader.data.StockListing",
    "فينانك_بيانات_ريدير_بيانات_سناب_بيانات_ريدير": "FinanceDataReader.data.SnapDataReader",
    "فينانك_بيانات_ريدير_بيانات_يتف_ليستينج": "FinanceDataReader.data.EtfListing",
    "فينانك_بيانات_ريدير_فريد_بيانات_فريد_ريدير": "FinanceDataReader.fred.data.FredReader",
    "فينانك_بيانات_ريدير_فريد_بيانات_فريد_ريدير_اقرأ": "FinanceDataReader.fred.data.FredReader.read",
    "فينانك_بيانات_ريدير_كركس_بيانات_كركس_ديلي_ديتيل_ريدير": "FinanceDataReader.krx.data.KrxDailyDetailReader",
    "فينانك_بيانات_ريدير_كركس_بيانات_كركس_ديلي_ديتيل_ريدير_اقرأ": "FinanceDataReader.krx.data.KrxDailyDetailReader.read",
    "فينانك_بيانات_ريدير_كركس_بيانات_كركس_ديلي_ريدير": "FinanceDataReader.krx.data.KrxDailyReader",
    "فينانك_بيانات_ريدير_كركس_بيانات_كركس_ديلي_ريدير_اقرأ": "FinanceDataReader.krx.data.KrxDailyReader.read",
    "فينانك_بيانات_ريدير_كركس_بيانات_كركس_ديليستينج_ريدير": "FinanceDataReader.krx.data.KrxDelistingReader",
    "فينانك_بيانات_ريدير_كركس_بيانات_كركس_ديليستينج_ريدير_اقرأ": "FinanceDataReader.krx.data.KrxDelistingReader.read",
    "فينانك_بيانات_ريدير_كركس_بيانات_كركس_فهرس_ريدير": "FinanceDataReader.krx.data.KrxIndexReader",
    "فينانك_بيانات_ريدير_كركس_بيانات_كركس_فهرس_ريدير_اقرأ": "FinanceDataReader.krx.data.KrxIndexReader.read",
    "فينانك_بيانات_ريدير_كركس_بيانات_كركس_فهرس_ريدير_ذاكرة_مؤقتة": "FinanceDataReader.krx.data.KrxIndexReaderCache",
    "فينانك_بيانات_ريدير_كركس_بيانات_كركس_فهرس_ريدير_ذاكرة_مؤقتة_اقرأ": "FinanceDataReader.krx.data.KrxIndexReaderCache.read",
    "فينانك_بيانات_ريدير_كركس_سناب_كركس_سناب_ريدير": "FinanceDataReader.krx.snap.KrxSnapReader",
    "فينانك_بيانات_ريدير_كركس_سناب_كركس_سناب_ريدير_اقرأ": "FinanceDataReader.krx.snap.KrxSnapReader.read",
    "فينانك_بيانات_ريدير_كركس_سناب_كركس_سناب_ريدير_ذاكرة_مؤقتة": "FinanceDataReader.krx.snap.KrxSnapReaderCache",
    "فينانك_بيانات_ريدير_كركس_سناب_كركس_سناب_ريدير_ذاكرة_مؤقتة_اقرأ": "FinanceDataReader.krx.snap.KrxSnapReaderCache.read",
    "فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ادمينيستراتيف": "FinanceDataReader.krx.listing.KrxAdministrative",
    "فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ادمينيستراتيف_اقرأ": "FinanceDataReader.krx.listing.KrxAdministrative.read",
    "فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ديليستينج": "FinanceDataReader.krx.listing.KrxDelisting",
    "فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ديليستينج_اقرأ": "FinanceDataReader.krx.listing.KrxDelisting.read",
    "فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ديليستينج_ذاكرة_مؤقتة": "FinanceDataReader.krx.listing.KrxDelistingCache",
    "فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ديليستينج_ذاكرة_مؤقتة_اقرأ": "FinanceDataReader.krx.listing.KrxDelistingCache.read",
    "فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ستوك_ليستينج": "FinanceDataReader.krx.listing.KrxStockListing",
    "فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ستوك_ليستينج_اقرأ": "FinanceDataReader.krx.listing.KrxStockListing.read",
    "فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ستوك_ليستينج_ذاكرة_مؤقتة": "FinanceDataReader.krx.listing.KrxStockListingCache",
    "فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ستوك_ليستينج_ذاكرة_مؤقتة_اقرأ": "FinanceDataReader.krx.listing.KrxStockListingCache.read",
    "فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ماركاب_ليستينج": "FinanceDataReader.krx.listing.KrxMarcapListing",
    "فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ماركاب_ليستينج_اقرأ": "FinanceDataReader.krx.listing.KrxMarcapListing.read",
    "فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ماركاب_ليستينج_ذاكرة_مؤقتة": "FinanceDataReader.krx.listing.KrxMarcapListingCache",
    "فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ماركاب_ليستينج_ذاكرة_مؤقتة_اقرأ": "FinanceDataReader.krx.listing.KrxMarcapListingCache.read",
    "فينانك_بيانات_ريدير_كلي_كمد_بريك": "FinanceDataReader.cli.cmd_price",
    "فينانك_بيانات_ريدير_كلي_كمد_سناب": "FinanceDataReader.cli.cmd_snap",
    "فينانك_بيانات_ريدير_كلي_كمد_ليستينج": "FinanceDataReader.cli.cmd_listing",
    "فينانك_بيانات_ريدير_كلي_مين": "FinanceDataReader.cli.main",
    "فينانك_بيانات_ريدير_ناسداق_ليستينج_ناسداق_ستوك_ليستينج": "FinanceDataReader.nasdaq.listing.NasdaqStockListing",
    "فينانك_بيانات_ريدير_ناسداق_ليستينج_ناسداق_ستوك_ليستينج_اقرأ": "FinanceDataReader.nasdaq.listing.NasdaqStockListing.read",
    "فينانك_بيانات_ريدير_نافير_بيانات_نافير_ديلي_ريدير": "FinanceDataReader.naver.data.NaverDailyReader",
    "فينانك_بيانات_ريدير_نافير_بيانات_نافير_ديلي_ريدير_اقرأ": "FinanceDataReader.naver.data.NaverDailyReader.read",
    "فينانك_بيانات_ريدير_نافير_سناب_ستوك_بريك_دقيقة": "FinanceDataReader.naver.snap.stock_price_minute",
    "فينانك_بيانات_ريدير_نافير_سناب_ستوك_بريك_يوم": "FinanceDataReader.naver.snap.stock_price_day",
    "فينانك_بيانات_ريدير_نافير_سناب_سيكتور_ستوك_قائمة": "FinanceDataReader.naver.snap.sector_stock_list",
    "فينانك_بيانات_ريدير_نافير_سناب_فاكتورس": "FinanceDataReader.naver.snap.factors",
    "فينانك_بيانات_ريدير_نافير_سناب_فري_عشري_معدل": "FinanceDataReader.naver.snap.free_float_rate",
    "فينانك_بيانات_ريدير_نافير_سناب_فينستات_ديتيل": "FinanceDataReader.naver.snap.finstate_detail",
    "فينانك_بيانات_ريدير_نافير_سناب_فينستات_سوماري": "FinanceDataReader.naver.snap.finstate_summary",
    "فينانك_بيانات_ريدير_نافير_سناب_ماركاب": "FinanceDataReader.naver.snap.marcap",
    "فينانك_بيانات_ريدير_نافير_سناب_نافير_سناب_ريدير": "FinanceDataReader.naver.snap.NaverSnapReader",
    "فينانك_بيانات_ريدير_نافير_سناب_نافير_سناب_ريدير_اقرأ": "FinanceDataReader.naver.snap.NaverSnapReader.read",
    "فينانك_بيانات_ريدير_نافير_سناب_وب": "FinanceDataReader.naver.snap.up",
    "فينانك_بيانات_ريدير_نافير_سناب_ينفيست_فهرس": "FinanceDataReader.naver.snap.invest_index",
    "فينانك_بيانات_ريدير_نافير_سناب_ينفيستورس": "FinanceDataReader.naver.snap.investors",
    "فينانك_بيانات_ريدير_نافير_ليستينج_نافير_ستوك_ليستينج": "FinanceDataReader.naver.listing.NaverStockListing",
    "فينانك_بيانات_ريدير_نافير_ليستينج_نافير_ستوك_ليستينج_اقرأ": "FinanceDataReader.naver.listing.NaverStockListing.read",
    "فينانك_بيانات_ريدير_نافير_ليستينج_نافير_يتف_ليستينج": "FinanceDataReader.naver.listing.NaverEtfListing",
    "فينانك_بيانات_ريدير_نافير_ليستينج_نافير_يتف_ليستينج_اقرأ": "FinanceDataReader.naver.listing.NaverEtfListing.read",
    "فينانك_بيانات_ريدير_نافير_ليستينج_نافير_يتف_ليستينج_اقرأ_كر": "FinanceDataReader.naver.listing.NaverEtfListing.read_kr",
    "فينانك_بيانات_ريدير_نافير_ليستينج_نافير_يتف_ليستينج_اقرأ_وس": "FinanceDataReader.naver.listing.NaverEtfListing.read_us",
    "فينانك_بيانات_ريدير_ويكيبيديا_ليستينج_ويكيبيديا_ستوك_ليستينج": "FinanceDataReader.wikipedia.listing.WikipediaStockListing",
    "فينانك_بيانات_ريدير_ويكيبيديا_ليستينج_ويكيبيديا_ستوك_ليستينج_اقرأ": "FinanceDataReader.wikipedia.listing.WikipediaStockListing.read",
    "فينانك_بيانات_ريدير_ياهو_بيانات_ياهو_ديلي_ريدير": "FinanceDataReader.yahoo.data.YahooDailyReader",
    "فينانك_بيانات_ريدير_ياهو_بيانات_ياهو_ديلي_ريدير_اقرأ": "FinanceDataReader.yahoo.data.YahooDailyReader.read",
    "فينانك_بيانات_ريدير_يكوس_بيانات_يكوس_بيانات_ريدير": "FinanceDataReader.ecos.data.EcosDataReader",
    "فينانك_بيانات_ريدير_يكوس_بيانات_يكوس_بيانات_ريدير_اقرأ": "FinanceDataReader.ecos.data.EcosDataReader.read",
    "فينانك_بيانات_ريدير_يكوس_بيانات_يكوس_مفتاح_حالة_بيانات_ريدير": "FinanceDataReader.ecos.data.EcosKeyStatDataReader",
    "فينانك_بيانات_ريدير_يكوس_بيانات_يكوس_مفتاح_حالة_بيانات_ريدير_اقرأ": "FinanceDataReader.ecos.data.EcosKeyStatDataReader.read",
    "فينانك_بيانات_ريدير_يكوس_سناب_يكوس_سناب_ريدير": "FinanceDataReader.ecos.snap.EcosSnapReader",
    "فينانك_بيانات_ريدير_يكوس_سناب_يكوس_سناب_ريدير_اقرأ": "FinanceDataReader.ecos.snap.EcosSnapReader.read",
    "فينانك_بيانات_ريدير_ينفيستينج_بيانات_ينفيستينج_ديلي_ريدير": "FinanceDataReader.investing.data.InvestingDailyReader",
    "فينانك_بيانات_ريدير_ينفيستينج_بيانات_ينفيستينج_ديلي_ريدير_اقرأ": "FinanceDataReader.investing.data.InvestingDailyReader.read",
    "فينانك_بيانات_ريدير_ينفيستينج_ليستينج_ينفيستينج_يتف_ليستينج": "FinanceDataReader.investing.listing.InvestingEtfListing",
    "فينانك_بيانات_ريدير_ينفيستينج_ليستينج_ينفيستينج_يتف_ليستينج_اقرأ": "FinanceDataReader.investing.listing.InvestingEtfListing.read",
}

FINANCE_DATAREADER_CONSTS = {
}

IMPORT_MODULES = ['FinanceDataReader', 'FinanceDataReader.chart.candle', 'FinanceDataReader.chart.plot', 'FinanceDataReader.cli', 'FinanceDataReader.data', 'FinanceDataReader.ecos.data', 'FinanceDataReader.ecos.snap', 'FinanceDataReader.fred.data', 'FinanceDataReader.investing.data', 'FinanceDataReader.investing.listing', 'FinanceDataReader.krx.data', 'FinanceDataReader.krx.listing', 'FinanceDataReader.krx.snap', 'FinanceDataReader.nasdaq.listing', 'FinanceDataReader.naver.data', 'FinanceDataReader.naver.listing', 'FinanceDataReader.naver.snap', 'FinanceDataReader.wikipedia.listing', 'FinanceDataReader.yahoo.data']
IMPORT_CHECK = r"(?<![\w.])(?:FinanceDataReader)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FINANCE_DATAREADER_HELP = [
    "# finance_datareader - مكتبة FinanceDataReader للغة APL",
]

_FINANCE_DATAREADER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _finance_datareader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FINANCE_DATAREADER_CONSTS:
        return FINANCE_DATAREADER_CONSTS[word]
    if word in FINANCE_DATAREADER_FUNCS:
        return FINANCE_DATAREADER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FINANCE_DATAREADER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FINANCE_DATAREADER_TOKEN.sub(_finance_datareader_replace, text)

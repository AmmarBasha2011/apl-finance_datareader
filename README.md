Last updated: 2026-12-05

# مكتبة finance_datareader للغة APL

مكتبة FinanceDataReader للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `FinanceDataReader`.

## التثبيت

```
عمار مكتبة تحميل finance_datareader
```

أو من داخل مشروعك:

```apl
استورد FinanceDataReader
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `FinanceDataReader`، فلازم تكون متسطبة:

```
pip install finance-datareader
```

## الكلمات اللي بتضيفها

**75 عنصراً عربياً** (الدوال: 75، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فينانك_بيانات_ريدير_بيانات_بيانات_ريدير` | `FinanceDataReader.data.DataReader` | دالة |
| `فينانك_بيانات_ريدير_بيانات_ستوك_ليستينج` | `FinanceDataReader.data.StockListing` | دالة |
| `فينانك_بيانات_ريدير_بيانات_سناب_بيانات_ريدير` | `FinanceDataReader.data.SnapDataReader` | دالة |
| `فينانك_بيانات_ريدير_بيانات_يتف_ليستينج` | `FinanceDataReader.data.EtfListing` | دالة |
| `فينانك_بيانات_ريدير_فريد_بيانات_فريد_ريدير` | `FinanceDataReader.fred.data.FredReader` | دالة |
| `فينانك_بيانات_ريدير_فريد_بيانات_فريد_ريدير_اقرأ` | `FinanceDataReader.fred.data.FredReader.read` | دالة |
| `فينانك_بيانات_ريدير_كركس_بيانات_كركس_ديلي_ديتيل_ريدير` | `FinanceDataReader.krx.data.KrxDailyDetailReader` | دالة |
| `فينانك_بيانات_ريدير_كركس_بيانات_كركس_ديلي_ديتيل_ريدير_اقرأ` | `FinanceDataReader.krx.data.KrxDailyDetailReader.read` | دالة |
| `فينانك_بيانات_ريدير_كركس_بيانات_كركس_ديلي_ريدير` | `FinanceDataReader.krx.data.KrxDailyReader` | دالة |
| `فينانك_بيانات_ريدير_كركس_بيانات_كركس_ديلي_ريدير_اقرأ` | `FinanceDataReader.krx.data.KrxDailyReader.read` | دالة |
| `فينانك_بيانات_ريدير_كركس_بيانات_كركس_ديليستينج_ريدير` | `FinanceDataReader.krx.data.KrxDelistingReader` | دالة |
| `فينانك_بيانات_ريدير_كركس_بيانات_كركس_ديليستينج_ريدير_اقرأ` | `FinanceDataReader.krx.data.KrxDelistingReader.read` | دالة |
| `فينانك_بيانات_ريدير_كركس_بيانات_كركس_فهرس_ريدير` | `FinanceDataReader.krx.data.KrxIndexReader` | دالة |
| `فينانك_بيانات_ريدير_كركس_بيانات_كركس_فهرس_ريدير_اقرأ` | `FinanceDataReader.krx.data.KrxIndexReader.read` | دالة |
| `فينانك_بيانات_ريدير_كركس_بيانات_كركس_فهرس_ريدير_ذاكرة_مؤقتة` | `FinanceDataReader.krx.data.KrxIndexReaderCache` | دالة |
| `فينانك_بيانات_ريدير_كركس_بيانات_كركس_فهرس_ريدير_ذاكرة_مؤقتة_اقرأ` | `FinanceDataReader.krx.data.KrxIndexReaderCache.read` | دالة |
| `فينانك_بيانات_ريدير_كركس_سناب_كركس_سناب_ريدير` | `FinanceDataReader.krx.snap.KrxSnapReader` | دالة |
| `فينانك_بيانات_ريدير_كركس_سناب_كركس_سناب_ريدير_اقرأ` | `FinanceDataReader.krx.snap.KrxSnapReader.read` | دالة |
| `فينانك_بيانات_ريدير_كركس_سناب_كركس_سناب_ريدير_ذاكرة_مؤقتة` | `FinanceDataReader.krx.snap.KrxSnapReaderCache` | دالة |
| `فينانك_بيانات_ريدير_كركس_سناب_كركس_سناب_ريدير_ذاكرة_مؤقتة_اقرأ` | `FinanceDataReader.krx.snap.KrxSnapReaderCache.read` | دالة |
| `فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ادمينيستراتيف` | `FinanceDataReader.krx.listing.KrxAdministrative` | دالة |
| `فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ادمينيستراتيف_اقرأ` | `FinanceDataReader.krx.listing.KrxAdministrative.read` | دالة |
| `فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ديليستينج` | `FinanceDataReader.krx.listing.KrxDelisting` | دالة |
| `فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ديليستينج_اقرأ` | `FinanceDataReader.krx.listing.KrxDelisting.read` | دالة |
| `فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ديليستينج_ذاكرة_مؤقتة` | `FinanceDataReader.krx.listing.KrxDelistingCache` | دالة |
| `فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ديليستينج_ذاكرة_مؤقتة_اقرأ` | `FinanceDataReader.krx.listing.KrxDelistingCache.read` | دالة |
| `فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ستوك_ليستينج` | `FinanceDataReader.krx.listing.KrxStockListing` | دالة |
| `فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ستوك_ليستينج_اقرأ` | `FinanceDataReader.krx.listing.KrxStockListing.read` | دالة |
| `فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ستوك_ليستينج_ذاكرة_مؤقتة` | `FinanceDataReader.krx.listing.KrxStockListingCache` | دالة |
| `فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ستوك_ليستينج_ذاكرة_مؤقتة_اقرأ` | `FinanceDataReader.krx.listing.KrxStockListingCache.read` | دالة |
| `فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ماركاب_ليستينج` | `FinanceDataReader.krx.listing.KrxMarcapListing` | دالة |
| `فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ماركاب_ليستينج_اقرأ` | `FinanceDataReader.krx.listing.KrxMarcapListing.read` | دالة |
| `فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ماركاب_ليستينج_ذاكرة_مؤقتة` | `FinanceDataReader.krx.listing.KrxMarcapListingCache` | دالة |
| `فينانك_بيانات_ريدير_كركس_ليستينج_كركس_ماركاب_ليستينج_ذاكرة_مؤقتة_اقرأ` | `FinanceDataReader.krx.listing.KrxMarcapListingCache.read` | دالة |
| `فينانك_بيانات_ريدير_كلي_كمد_بريك` | `FinanceDataReader.cli.cmd_price` | دالة |
| `فينانك_بيانات_ريدير_كلي_كمد_سناب` | `FinanceDataReader.cli.cmd_snap` | دالة |
| `فينانك_بيانات_ريدير_كلي_كمد_ليستينج` | `FinanceDataReader.cli.cmd_listing` | دالة |
| `فينانك_بيانات_ريدير_كلي_مين` | `FinanceDataReader.cli.main` | دالة |
| `فينانك_بيانات_ريدير_ناسداق_ليستينج_ناسداق_ستوك_ليستينج` | `FinanceDataReader.nasdaq.listing.NasdaqStockListing` | دالة |
| `فينانك_بيانات_ريدير_ناسداق_ليستينج_ناسداق_ستوك_ليستينج_اقرأ` | `FinanceDataReader.nasdaq.listing.NasdaqStockListing.read` | دالة |
| `فينانك_بيانات_ريدير_نافير_بيانات_نافير_ديلي_ريدير` | `FinanceDataReader.naver.data.NaverDailyReader` | دالة |
| `فينانك_بيانات_ريدير_نافير_بيانات_نافير_ديلي_ريدير_اقرأ` | `FinanceDataReader.naver.data.NaverDailyReader.read` | دالة |
| `فينانك_بيانات_ريدير_نافير_سناب_ستوك_بريك_دقيقة` | `FinanceDataReader.naver.snap.stock_price_minute` | دالة |
| `فينانك_بيانات_ريدير_نافير_سناب_ستوك_بريك_يوم` | `FinanceDataReader.naver.snap.stock_price_day` | دالة |
| `فينانك_بيانات_ريدير_نافير_سناب_سيكتور_ستوك_قائمة` | `FinanceDataReader.naver.snap.sector_stock_list` | دالة |
| `فينانك_بيانات_ريدير_نافير_سناب_فاكتورس` | `FinanceDataReader.naver.snap.factors` | دالة |
| `فينانك_بيانات_ريدير_نافير_سناب_فري_عشري_معدل` | `FinanceDataReader.naver.snap.free_float_rate` | دالة |
| `فينانك_بيانات_ريدير_نافير_سناب_فينستات_ديتيل` | `FinanceDataReader.naver.snap.finstate_detail` | دالة |
| `فينانك_بيانات_ريدير_نافير_سناب_فينستات_سوماري` | `FinanceDataReader.naver.snap.finstate_summary` | دالة |
| `فينانك_بيانات_ريدير_نافير_سناب_ماركاب` | `FinanceDataReader.naver.snap.marcap` | دالة |
| `فينانك_بيانات_ريدير_نافير_سناب_نافير_سناب_ريدير` | `FinanceDataReader.naver.snap.NaverSnapReader` | دالة |
| `فينانك_بيانات_ريدير_نافير_سناب_نافير_سناب_ريدير_اقرأ` | `FinanceDataReader.naver.snap.NaverSnapReader.read` | دالة |
| `فينانك_بيانات_ريدير_نافير_سناب_وب` | `FinanceDataReader.naver.snap.up` | دالة |
| `فينانك_بيانات_ريدير_نافير_سناب_ينفيست_فهرس` | `FinanceDataReader.naver.snap.invest_index` | دالة |
| `فينانك_بيانات_ريدير_نافير_سناب_ينفيستورس` | `FinanceDataReader.naver.snap.investors` | دالة |
| `فينانك_بيانات_ريدير_نافير_ليستينج_نافير_ستوك_ليستينج` | `FinanceDataReader.naver.listing.NaverStockListing` | دالة |
| `فينانك_بيانات_ريدير_نافير_ليستينج_نافير_ستوك_ليستينج_اقرأ` | `FinanceDataReader.naver.listing.NaverStockListing.read` | دالة |
| `فينانك_بيانات_ريدير_نافير_ليستينج_نافير_يتف_ليستينج` | `FinanceDataReader.naver.listing.NaverEtfListing` | دالة |
| `فينانك_بيانات_ريدير_نافير_ليستينج_نافير_يتف_ليستينج_اقرأ` | `FinanceDataReader.naver.listing.NaverEtfListing.read` | دالة |
| `فينانك_بيانات_ريدير_نافير_ليستينج_نافير_يتف_ليستينج_اقرأ_كر` | `FinanceDataReader.naver.listing.NaverEtfListing.read_kr` | دالة |
| `فينانك_بيانات_ريدير_نافير_ليستينج_نافير_يتف_ليستينج_اقرأ_وس` | `FinanceDataReader.naver.listing.NaverEtfListing.read_us` | دالة |
| `فينانك_بيانات_ريدير_ويكيبيديا_ليستينج_ويكيبيديا_ستوك_ليستينج` | `FinanceDataReader.wikipedia.listing.WikipediaStockListing` | دالة |
| `فينانك_بيانات_ريدير_ويكيبيديا_ليستينج_ويكيبيديا_ستوك_ليستينج_اقرأ` | `FinanceDataReader.wikipedia.listing.WikipediaStockListing.read` | دالة |
| `فينانك_بيانات_ريدير_ياهو_بيانات_ياهو_ديلي_ريدير` | `FinanceDataReader.yahoo.data.YahooDailyReader` | دالة |
| `فينانك_بيانات_ريدير_ياهو_بيانات_ياهو_ديلي_ريدير_اقرأ` | `FinanceDataReader.yahoo.data.YahooDailyReader.read` | دالة |
| `فينانك_بيانات_ريدير_يكوس_بيانات_يكوس_بيانات_ريدير` | `FinanceDataReader.ecos.data.EcosDataReader` | دالة |
| `فينانك_بيانات_ريدير_يكوس_بيانات_يكوس_بيانات_ريدير_اقرأ` | `FinanceDataReader.ecos.data.EcosDataReader.read` | دالة |
| `فينانك_بيانات_ريدير_يكوس_بيانات_يكوس_مفتاح_حالة_بيانات_ريدير` | `FinanceDataReader.ecos.data.EcosKeyStatDataReader` | دالة |
| `فينانك_بيانات_ريدير_يكوس_بيانات_يكوس_مفتاح_حالة_بيانات_ريدير_اقرأ` | `FinanceDataReader.ecos.data.EcosKeyStatDataReader.read` | دالة |
| `فينانك_بيانات_ريدير_يكوس_سناب_يكوس_سناب_ريدير` | `FinanceDataReader.ecos.snap.EcosSnapReader` | دالة |
| `فينانك_بيانات_ريدير_يكوس_سناب_يكوس_سناب_ريدير_اقرأ` | `FinanceDataReader.ecos.snap.EcosSnapReader.read` | دالة |
| `فينانك_بيانات_ريدير_ينفيستينج_بيانات_ينفيستينج_ديلي_ريدير` | `FinanceDataReader.investing.data.InvestingDailyReader` | دالة |
| `فينانك_بيانات_ريدير_ينفيستينج_بيانات_ينفيستينج_ديلي_ريدير_اقرأ` | `FinanceDataReader.investing.data.InvestingDailyReader.read` | دالة |
| `فينانك_بيانات_ريدير_ينفيستينج_ليستينج_ينفيستينج_يتف_ليستينج` | `FinanceDataReader.investing.listing.InvestingEtfListing` | دالة |
| `فينانك_بيانات_ريدير_ينفيستينج_ليستينج_ينفيستينج_يتف_ليستينج_اقرأ` | `FinanceDataReader.investing.listing.InvestingEtfListing.read` | دالة |

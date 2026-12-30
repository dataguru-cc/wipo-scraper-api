# WIPO Scraper API

Scrape WIPO with a JSON API. This repo has working Python examples for DataGuru's WIPO scraper APIs: WIPO Law Details, WIPO Trademark & IP Law Search and WIPO Trademark Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0015 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## WIPO APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [WIPO Law Details](#wipo-law-details) | Extract full IP legislation, treaty, or judicial decision metadata and PDF links from WIPO Lex. | $0.0015 | [https://dataguru.cc/apis/wipo-law-details/](https://dataguru.cc/apis/wipo-law-details/) |
| [WIPO Trademark & IP Law Search](#wipo-trademark-ip-law-search) | Search WIPO Madrid Monitor international trademarks and WIPO Lex IP legislation, treaties, and judgments by keyword or registration number. | $0.0018 | [https://dataguru.cc/apis/wipo-search/](https://dataguru.cc/apis/wipo-search/) |
| [WIPO Trademark Details](#wipo-trademark-details) | Extract international trademark registration details, designated countries, classes, and real-time transaction history from WIPO Madrid Monitor. | $0.0018 | [https://dataguru.cc/apis/wipo-trademark-details/](https://dataguru.cc/apis/wipo-trademark-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/wipo-scraper-api.git
cd wipo-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py wipo-law-details
```

## Examples

Every example covers all 3 WIPO APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O wipo.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### WIPO Law Details

Extract full IP legislation, treaty, or judicial decision metadata and PDF links from WIPO Lex.

- Endpoint: `POST https://api.dataguru.cc/api/v1/wipo/law-details`
- Price: $0.0015 per successful request ($1.50 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/wipo-law-details/
- Documentation: https://dataguru.cc/documentation/wipo-law-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `record_type` | string | no | Record type when passing a bare ID (legislation, treaty, judgment, or auto) Default: `auto`. |
| `target` | string | yes | WIPO Lex record ID or full detail URL (e.g. 11262, https://www.wipo.int/wipolex/en/legislation/details/11262) |

**Response fields:** `id`, `record_type`, `title`, `jurisdiction`, `summary`, `metadata`, `documents`, `url`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/wipo/law-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "https://www.wipo.int/wipolex/en/legislation/details/11262"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "id": "11262",
  "record_type": "legislation",
  "title": "Law on the Protection of Patent Rights, Afghanistan",
  "jurisdiction": "Afghanistan",
  "summary": null,
  "metadata": {
    "Year of Version": "1967",
    "Dates": {
      "Adopted": "June 10, 1967"
    },
    "Type of Text": "Main IP Laws",
    "Subject Matter": "Patents (Inventions)",
    "Pashto": "د مخترع او مكتشف د حقوقو د ملاتړ قانون",
    "WIPO Lex No.": "AF015"
  },
  "documents": [
    {
      "label": "د مخترع او مكتشف د حقوقو د ملاتړ قانون",
      "url": "https://wipolex-res.wipo.int/edocs/lexdocs/laws/ps/af/af015ps.pdf?last-modified=1383304506&Expires=1797945733&Signature=aPjrkG8zXx0c2JmSdxL-f0CAg-m4arJAXmEbDju3y4u3MEEHIQT46UUYj1nSFtjOUtkOj38OoH0Wll8NROfG3SZhFrGVFrmVfkPbQMH814mGedyP3vJfSm3PuRKQIhFviv1hc9vUDr5iEOKwsDjGTOQ3fL3oyTTyV7f1pxlvTyKq5JZQxB6Y3ILvQ8pJ66NiV8QcG2BLgFf~3gioj9ZwMacHLHoDYLoFl48J~psNPbGJhix6kNMpyyei0f7rM0pGg7RNWR5jhqX52RFKmsTHFsFNNT4okUfbvBilB5itLBF~cbj5oCneL0evHE39fbgFngEIzk1QYLosEQUgbTgelA__&Key-Pair-Id=K1QGBX7Y6FHYJN"
    }
  ],
  "url": "https://www.wipo.int/wipolex/en/legislation/details/11262",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "WIPO Law Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### WIPO Trademark & IP Law Search

Search WIPO Madrid Monitor international trademarks and WIPO Lex IP legislation, treaties, and judgments by keyword or registration number.

- Endpoint: `POST https://api.dataguru.cc/api/v1/wipo/search`
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/wipo-search/
- Documentation: https://dataguru.cc/documentation/wipo-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum results per record type Default: `25`. |
| `page` | integer | no | Results page number Default: `1`. |
| `query` | string | yes | Brand name, IRN, Madrid field expression (e.g. BRAND:nike), or legal keyword |
| `record_type` | string | no | Record scope to search (all, trademark, legislation, treaty, or judgment) Default: `all`. |
| `sort` | string | no | Madrid Monitor sort order (e.g. score desc) Default: `score desc`. |

**Response fields:** `query`, `record_type`, `page`, `limit`, `total_trademark_results`, `total_legislation_results`, `total_treaty_results`, `total_judgment_results`, `trademarks`, `legislation`, `treaties`, `judgments`, `errors`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/wipo/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "copyright"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "copyright",
  "record_type": "all",
  "page": 1,
  "limit": 25,
  "total_trademark_results": 8,
  "total_legislation_results": 1914,
  "total_treaty_results": 14,
  "total_judgment_results": 224,
  "trademarks": [
    {
      "id": "ROM.0525345",
      "international_registration_number": "525345",
      "wordmark": "COPYRIGHT",
      "status": "DEL_REN2",
      "origin_country": "DT",
      "registration_date": "1988-07-11",
      "expiration_date": "2018-07-11",
      "notification_date": "1995-02-27",
      "holders": [
        "Otto (GmbH & Co KG)"
      ],
      "holder_country": [
        "DE"
      ],
      "holder_address": [
        "Wandsbeker Str. 3-7 22179 Hamburg DE",
        "DE"
      ],
      "representatives": [],
      "representative_country": [],
      "representative_address": [],
      "nice_classes": [
        "25"
      ],
      "vienna_classes": [
        "03.07.15",
        "27.05.10",
        "27.05.17"
      ],
      "designated_countries": [
        "AT",
        "BX",
        "BY",
        "CZ",
        "DE"
      ],
      "basic_application_numbers": [],
      "basic_registration_numbers": [
        "1 098 179"
      ],
      "source": "ROM",
      "image_url": "https://www3.wipo.int/madrid/monitor/jsp/data.jsp?SOURCE=ROM&TYPE=jpg&KEY=525345.jpg",
      "url": "https://www3.wipo.int/madrid/monitor/en/#doc=ROM.0525345"
    },
    {
      "id": "ROM.0906528",
      "international_registration_number": "906528",
      "wordmark": "ANIMAL COPYRIGHT",
      "status": "DEL_CBNT",
      "origin_country": "US",
      "registration_date": "2006-08-08",
      "expiration_date": "2009-11-02",
      "notification_date": "2007-11-14",
      "holders": [
        "Animal Copyright Foundation"
      ],
      "holder_country": [
        "US"
      ],
      "holder_address": [
        "210 East 5th Street New York, NY 10003 US",
        "US"
      ],
      "representatives": [
        "Jeffrey S. Steen Carter, DeLuca, Farrell & Schmidt, LLP"
      ],
      "representative_country": [
        "US"
      ],
      "representative_address": [
        "445 Broad Hollow Road Suite 420 Melville, NY 11747 US",
        "US"
      ],
      "nice_classes": [
        "35",
        "45"
      ],
      "vienna_classes": [],
      "designated_countries": [
        "AU",
        "BX",
        "CH",
        "CN",
        "CZ"
      ],
      "basic_application_numbers": [
        "76655741"
      ],
      "basic_registration_numbers": [],
      "source": "ROM",
      "image_url": null,
      "url": "https://www3.wipo.int/madrid/monitor/en/#doc=ROM.0906528"
    },
    {
      "id": "ROM.1037670",
      "international_registration_number": "1037670",
      "wordmark": "FASTRACK The Digital Copyright Network",
      "status": "DEL_CBNT",
      "origin_country": "EM",
      "registration_date": "2009-11-21",
      "expiration_date": "2013-01-09",
      "notification_date": "2010-10-04",
      "holders": [
        "FT THE DIGITAL COPYRIGHT NETWORK SAS"
      ],
      "holder_country": [
        "FR"
      ],
      "holder_address": [
        "130, rue Cardinet F-75017 Paris FR",
        "FR"
      ],
      "representatives": [
        "CLAUDE GAILLARD"
      ],
      "representative_country": [
        "FR"
      ],
      "representative_address": [
        "130, rue Cardinet F-75017 Paris FR",
        "FR"
      ],
      "nice_classes": [
        "35",
        "38",
        "42"
      ],
      "vienna_classes": [
        "27.05.01"
      ],
      "designated_countries": [
        "AU",
        "CH",
        "JP",
        "US"
      ],
      "basic_application_numbers": [
        "003002094"
      ],
      "basic_registration_numbers": [
        "003002094"
      ],
      "source": "ROM",
      "image_url": "https://www3.wipo.int/madrid/monitor/jsp/data.jsp?SOURCE=ROM&TYPE=jpg&KEY=1037670.jpg",
      "url": "https://www3.wipo.int/madrid/monitor/en/#doc=ROM.1037670"
    }
  ],
  "legislation": [
    {
      "id": "10197",
      "jurisdiction": "Afghanistan",
      "type_of_text": "Main IP Laws",
      "year": "2008",
      "dates": "Adopted : July 21, 2008",
      "title": "Law Supporting the Rights of Authors, Composers, Artists and Researchers (Copyright Law)",
      "subject_matter": "Copyright and Related Rights (Neighboring Rights) Enforcement of IP and Related Laws Traditional Cultural Expressions IP Regulatory Body",
      "url": "https://www.wipo.int/wipolex/en/legislation/details/10197"
    },
    {
      "id": "21599",
      "jurisdiction": "Albania",
      "type_of_text": "Main IP Laws",
      "year": "2022",
      "dates": "Published : May 11, 2022 Adopted : April 14, 2022",
      "title": "Law No. 37/2022 of April 14, 2022, on Amendments to Law No. 35/2016 on Copyright and Related Rights",
      "subject_matter": "Copyright and Related Rights (Neighboring Rights)",
      "url": "https://www.wipo.int/wipolex/en/legislation/details/21599"
    },
    {
      "id": "21610",
      "jurisdiction": "Albania",
      "type_of_text": "Main IP Laws",
      "year": "2022",
      "dates": "Status as of : May 16, 2022 Published : April 20, 2016 Adopted : March 31, 2016",
      "title": "Law No. 35/2016 dated 31.03.2016 on Copyright and Related Rights, (amended by Law No. 37/2022 dated 14.04.2022)",
      "subject_matter": "Copyright and Related Rights (Neighboring Rights)",
      "url": "https://www.wipo.int/wipolex/en/legislation/details/21610"
    }
  ],
  "treaties": [
    {
      "id": "16",
      "title": "WIPO Copyright Treaty",
      "associated_entity": "World Intellectual Property Organization (WIPO)",
      "date_of_adoption": "December 20, 1996",
      "entry_into_force": "March 6, 2002",
      "url": "https://www.wipo.int/wipolex/en/treaties/details/16"
    },
    {
      "id": "398",
      "title": "Buenos Aires Convention on Literary and Artistic Copyright",
      "associated_entity": "Argentina",
      "date_of_adoption": "August 11, 1910",
      "entry_into_force": "August 1, 1911",
      "url": "https://www.wipo.int/wipolex/en/treaties/details/398"
    },
    {
      "id": "929",
      "title": "Agreement on Cooperation in Organization of Interstate Exchange of Information and Establishment of National Databases on Copyright and Related Rights",
      "associated_entity": "Commonwealth of Independent States (CIS)",
      "date_of_adoption": "November 20, 2009",
      "entry_into_force": "October 16, 2010",
      "url": "https://www.wipo.int/wipolex/en/treaties/details/929"
    }
  ],
  "judgments": [
    {
      "id": "1564",
      "jurisdiction": "2022 WIPO Intellectual Property Judges Forum",
      "judgment_date": "June 1, 2022",
      "issuing_authority": "Supreme Court of Judicature of Jamaica",
      "citation": "Session 8: Supreme Court of Jamaica [2022]: Cabel Stephenson v Doreen Hibbert, Cressida Rattigan and Leba Thomas, Case No. JMSC Civ. 65",
      "subject_matter": "Copyright and Related Rights (Neighboring Rights)",
      "wipolex_no": "22FORUM040-j",
      "url": "https://www.wipo.int/wipolex/en/judgments/details/1564"
    },
    {
      "id": "1563",
      "jurisdiction": "2022 WIPO Intellectual Property Judges Forum",
      "judgment_date": "March 26, 2021",
      "issuing_authority": "Court of Appeal of England and Wales",
      "citation": "Session 6: Court of Appeal, United Kingdom [2021]: TuneIn Inc v Warner Music UK Ltd and Anor [2021] EWCA Civ 441",
      "subject_matter": "Copyright and Related Rights (Neighboring Rights) Enforcement of IP and Related Laws",
      "wipolex_no": "22FORUM039-j",
      "url": "https://www.wipo.int/wipolex/en/judgments/details/1563"
    },
    {
      "id": "1540",
      "jurisdiction": "2022 WIPO Intellectual Property Judges Forum",
      "judgment_date": "December 24, 2019",
      "issuing_authority": "Nanshan District People’s Court",
      "citation": "Session 3: Nanshan District People’s Court, Shenzhen, Guangdong, China [2019]: Shenzhen Tencent v. Shanghai Yingxun, Case No. Y0305MC No. 14010",
      "subject_matter": "Copyright and Related Rights (Neighboring Rights)",
      "wipolex_no": "22FORUM016-j",
      "url": "https://www.wipo.int/wipolex/en/judgments/details/1540"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "WIPO Trademark & IP Law Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### WIPO Trademark Details

Extract international trademark registration details, designated countries, classes, and real-time transaction history from WIPO Madrid Monitor.

- Endpoint: `POST https://api.dataguru.cc/api/v1/wipo/trademark-details`
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/wipo-trademark-details/
- Documentation: https://dataguru.cc/documentation/wipo-trademark-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `include_history` | boolean | no | Include real-time transaction history from Madrid Monitor Default: `True`. |
| `target` | string | yes | Madrid International Registration Number (IRN), document ID, or Madrid Monitor URL (e.g. 652471, ROM.0652471) |

**Response fields:** `id`, `international_registration_number`, `wordmark`, `status`, `origin_country`, `registration_date`, `expiration_date`, `notification_date`, `holders`, `holder_country`, `holder_address`, `representatives`, `representative_country`, `representative_address`, `nice_classes`, `vienna_classes`, `designated_countries`, `basic_application_numbers`, `basic_registration_numbers`, `source`, `total_matches`, `transaction_history`, `image_url`, `url`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/wipo/trademark-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "652471"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "id": "ROM.0652471",
  "international_registration_number": "652471",
  "wordmark": "NIKE",
  "status": "ACT",
  "origin_country": "ES",
  "registration_date": "1996-04-16",
  "expiration_date": "2036-04-16",
  "notification_date": "2008-01-25",
  "holders": [
    "CAMPOMAR, S.L."
  ],
  "holder_country": [
    "ES"
  ],
  "holder_address": [
    "avenida de España 9 E-11701 CEUTA ES",
    "ES"
  ],
  "representatives": [
    "HERRERO & ASOCIADOS"
  ],
  "representative_country": [
    "ES"
  ],
  "representative_address": [
    "Edificio Aqua. Calle Agustín de Foxá, 4-10 E-28036 Madrid ES",
    "ES"
  ],
  "nice_classes": [
    "3"
  ],
  "vienna_classes": [],
  "designated_countries": [
    "SG",
    "AT",
    "BG",
    "CU",
    "DZ"
  ],
  "basic_application_numbers": [],
  "basic_registration_numbers": [
    "1.226.437"
  ],
  "source": "ROM",
  "image_url": null,
  "url": "https://www3.wipo.int/madrid/monitor/en/#doc=ROM.0652471",
  "total_matches": 1,
  "transaction_history": [
    {
      "transaction_type": "EN",
      "description": "New application",
      "interested_office": "ES",
      "registration_date": "19960422",
      "notification_date": "19960509",
      "status": null,
      "status_date": null,
      "gazette_number": "1996/2",
      "document_id": "85454501"
    },
    {
      "transaction_type": "RF",
      "description": "Refusal",
      "interested_office": "CU",
      "registration_date": null,
      "notification_date": null,
      "status": "A",
      "status_date": "19961217",
      "gazette_number": null,
      "document_id": "94970801"
    },
    {
      "transaction_type": "RF",
      "description": "Refusal",
      "interested_office": "CU",
      "registration_date": "19970117",
      "notification_date": "19970120",
      "status": null,
      "status_date": null,
      "gazette_number": "1997/1",
      "document_id": "98871201"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "WIPO Trademark Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).

# Changelog

## 0.4.2 (2026-12-16)

- New wording in the README and the plugin description: clean web data back. The product name is written datafor.dev in every skill. Tools, parameters and credit costs are unchanged.

## 0.4.1 (2026-12-15)

- `competitor-product-tracking`: one product of a Shopify store by its URL (`shopify_products` with `product`, 2 credits).

## 0.4.0 (2026-12-14)

- `competitor-product-tracking`: stores on Akinon (`akinon_products`), Ticimax (`ticimax_products`), SAP Commerce (`hybris_products`) and Magento (`magento_products`), Mango in 82 countries (`mango_products`) and single-brand stores such as DeFacto and Beymen Club (`brand_store_products`).

## 0.3.0 (2026-12-14)

- New skill `page-data-extraction`: any public page to JSON with only the fields the user asks for (`url_scraper` with `extract_fields`, `extract_schema` or `extract_prompt`), the page's own structured data first, checks on `json_unverified` and long pages, CSV output.
- `content-and-competitor-pages`: pricing pages are read straight into a plan table with `extract_schema`.
- `competitor-product-tracking`: stores without a dedicated tool are snapshotted with `url_scraper` and `extract_fields`.

## 0.2.0 (2026-12-11)

- `marketplace-seller-research`: Trendyol reviews (`trendyol_reviews`), Amazon product details (`amazon_product_detail`) and Amazon search inside one category (`amazon_search` `category`).
- `competitor-product-tracking`: Migros, Macrocenter, Tazedirekt, Mion and Petimo (`migros_products`) and new-car prices from 29 car brands (`car_prices`).

## 0.1.0 (2026-12-07)

- First release: five Agent Skills for the datafor.dev MCP server, one per persona: `seo-serp-research`, `content-and-competitor-pages`, `marketplace-seller-research`, `google-ads-keyword-plan` and `competitor-product-tracking`.
- Claude Code plugin marketplace `datafor` with the plugin `datafor`, which adds the skills and the hosted MCP server `https://mcp.datafor.dev/mcp`.
- Installs with `npx skills add Datafor-dev/skills` or by copying a skill folder.
- CI checks every `SKILL.md` frontmatter and every JSON file.

# Changelog

## 0.2.0 (2026-12-11)

- `marketplace-seller-research`: Trendyol reviews (`trendyol_reviews`), Amazon product details (`amazon_product_detail`) and Amazon search inside one category (`amazon_search` `category`).
- `competitor-product-tracking`: Migros, Macrocenter, Tazedirekt, Mion and Petimo (`migros_products`) and new-car prices from 29 car brands (`car_prices`).

## 0.1.0 (2026-12-07)

- First release: five Agent Skills for the datafor.dev MCP server, one per persona: `seo-serp-research`, `content-and-competitor-pages`, `marketplace-seller-research`, `google-ads-keyword-plan` and `competitor-product-tracking`.
- Claude Code plugin marketplace `datafor` with the plugin `datafor`, which adds the skills and the hosted MCP server `https://mcp.datafor.dev/mcp`.
- Installs with `npx skills add Datafor-dev/skills` or by copying a skill folder.
- CI checks every `SKILL.md` frontmatter and every JSON file.

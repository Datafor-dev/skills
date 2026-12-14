<p align="center">
  <a href="https://datafor.dev">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/datafor-logo-on-dark.svg">
      <img src="./assets/datafor-logo.svg" alt="datafor.dev" height="56">
    </picture>
  </a>
</p>

<h3 align="center">Stop writing scrapers. 2,500+ are ready for your agent.</h3>

<p align="center">
  Agent Skills that turn live web data into finished SEO, marketing, marketplace and competitor research,<br>
  for Claude Code, Claude, Cursor, Codex and any agent that reads <code>SKILL.md</code>.
</p>

---

datafor.dev is a web data API and MCP server for AI agents: 2,500+ ready-made scrapers, search results and keyword data behind one API key.

This repository holds six skills, one per job. Each skill tells your agent which datafor.dev tool to call, with which parameters, what it costs, and how to lay out the answer. Install them as a Claude Code plugin and you get the skills and the hosted datafor.dev MCP server in one step.

## What you can ask

| Skill | For | Ask your agent | Tools it uses |
|---|---|---|---|
| [`seo-serp-research`](./skills/seo-serp-research/SKILL.md) | SEO analysts | "Who ranks top 10 for *running shoes* in Germany, and which shopping ads show?" · "Where does example.com rank for these 15 keywords in the UK?" · "Expand *protein powder* into long-tail keywords." | `google_serp`, `google_keyword_suggestor`, `google_ads_keyword_planner` |
| [`content-and-competitor-pages`](./skills/content-and-competitor-pages/SKILL.md) | Digital marketers | "Read these five competitor landing pages and compare their offers, claims and pricing." · "Which topics around *meal prep* have real search volume?" | `url_scraper`, `google_serp`, `google_keyword_suggestor`, `google_ads_keyword_planner` |
| [`marketplace-seller-research`](./skills/marketplace-seller-research/SKILL.md) | Amazon and Trendyol sellers | "Who else sells this product on Trendyol, and who has the buybox?" · "What are this competitor store's best sellers?" · "Check *standing desk* on Amazon US, UK and Germany: price, rating, is Amazon the seller?" | `trendyol_product_detail`, `trendyol_search`, `trendyol_store_products`, `trendyol_reviews`, `amazon_search`, `amazon_product_detail` |
| [`google-ads-keyword-plan`](./skills/google-ads-keyword-plan/SKILL.md) | Google Ads advertisers | "Build a keyword plan for my landing page: volume, competition, CPC range, ad groups and negatives." · "Who shows shopping ads for *wireless earbuds*?" | `google_ads_keyword_planner`, `google_serp`, `google_keyword_suggestor`, `url_scraper` |
| [`page-data-extraction`](./skills/page-data-extraction/SKILL.md) | Analysts and developers who need data from any website | "Get every product on this category page with name, price and stock as a CSV." · "Pull the spec table from these 10 product pages." | `url_scraper` (`extract_fields`, `extract_schema`, `structured_data`) |
| [`competitor-product-tracking`](./skills/competitor-product-tracking/SKILL.md) | Teams tracking competitors' products | "Snapshot everything this Shopify store sells." · "What did Massimo Dutti add as new arrivals in Spain?" · "Compare with last week's snapshot: new items, price cuts, stock-outs." | `shopify_products`, `inditex_products`, `trendyol_store_products`, `akinon_products`, `ticimax_products`, `hybris_products`, `magento_products`, `mango_products`, `brand_store_products`, `migros_products`, `car_prices` |

Every skill states the credit cost before a batch, asks before more than about 20 requests, and uses batch inputs (`queries`, `urls`, `products`) where a tool has them.

## Install

### Claude Code (plugin: skills and MCP server together)

```
/plugin marketplace add Datafor-dev/skills
/plugin install datafor@datafor
```

Or from your shell:

```bash
claude plugin marketplace add Datafor-dev/skills
claude plugin install datafor@datafor
```

The plugin adds the six skills and the hosted datafor.dev MCP server (`https://mcp.datafor.dev/mcp`). Run `/mcp`, pick `plugin:datafor:datafor`, and sign in with your datafor.dev account. Skills load on their own when a request matches; you can also run one by name, such as `/datafor:seo-serp-research`.

### claude.ai and Cowork

Open [your plugins](https://claude.ai/customize/plugins/yours), choose **Add > Add marketplace**, and enter `https://github.com/Datafor-dev/skills`. After you add the plugin, connect the datafor.dev connector under **Connectors** on the plugin's page.

### Other agents (Cursor, Codex, Gemini CLI, and more)

```bash
npx skills add Datafor-dev/skills
```

This uses the [skills CLI](https://github.com/vercel-labs/skills). Add `--skill marketplace-seller-research` to install a single skill, or `-g` to install for all projects. Skills do not bring the MCP server with them, so also [connect datafor.dev](#connect-datafordev).

### Manually

Copy a skill folder into your skills directory, for example for Claude Code:

```bash
git clone https://github.com/Datafor-dev/skills datafor-skills
cp -r datafor-skills/skills/seo-serp-research ~/.claude/skills/
```

Use `.claude/skills/` inside a project instead of `~/.claude/skills/` to share it with your team through git.

## Connect datafor.dev

Skip this if you installed the Claude Code plugin; it connects the server for you.

**Hosted server (recommended, no key).** Add `https://mcp.datafor.dev/mcp` (Streamable HTTP) and sign in with your datafor.dev account.

```bash
claude mcp add --transport http --scope user datafor https://mcp.datafor.dev/mcp
```

In Claude.ai and Claude Desktop: **Settings → Connectors → Add custom connector**, then paste the URL. Guides for Cursor, VS Code, Windsurf, Codex, Gemini CLI and ChatGPT: [datafor.dev/docs/mcp](https://datafor.dev/docs/mcp).

**Local package with an API key.** For clients that run a command, CI jobs and agents without a browser sign-in. Create a key at [app.datafor.dev/api-keys](https://app.datafor.dev/api-keys) (the free plan needs no card).

```json
{
  "mcpServers": {
    "datafor": {
      "command": "npx",
      "args": ["-y", "datafor-mcp"],
      "env": { "DATAFOR_API_KEY": "sk_your_key" }
    }
  }
}
```

Already connected the hosted URL in Claude Code and installing the plugin too? Claude Code sees the same URL and connects once. If you use the local `npx` package as well as the plugin, you get two copies of the tools: turn one off in `/mcp`.

## Credits

- Google tools (`google_serp`, `google_keyword_suggestor`, `google_ads_keyword_planner`) cost 5 credits per request, standard tools 1, residential-proxy requests 10. JSON extraction with `url_scraper` adds 4 per 60,000 characters of page text. Each tool's description in your client states its exact price.
- Only requests that return data are billed; failed requests are refunded automatically.
- datafor.dev may ask you to approve credit use before a call runs. The skills never approve on your behalf.
- `what_can_datafor_do`, `get_balance` and `get_run` are free.
- Free plan, no credit card. [Pricing](https://datafor.dev/pricing)

## Beyond these skills

- **2,500+ APIs.** The MCP tools cover the most-used scrapers; the full catalog lists 2,500+ APIs. Live ones run today through the REST API, and the rest are on the roadmap. Browse them at [datafor.dev/catalogs](https://datafor.dev/catalogs) or in [Datafor-dev/catalogs](https://github.com/Datafor-dev/catalogs).
- **Logo API.** Any company's logo from its domain or name, ready for an `<img>` tag: [datafor.dev/products/logo-api](https://datafor.dev/products/logo-api).

## Repository layout

```
.claude-plugin/marketplace.json   marketplace "datafor" with one plugin, "datafor"
.claude-plugin/plugin.json        plugin manifest
.mcp.json                         hosted datafor.dev MCP server for the plugin
skills/<name>/SKILL.md            one folder per skill (Agent Skills format)
```

The repository root is both the marketplace and the plugin, so the same `skills/` folder serves Claude Code plugins, `npx skills add` and manual copies. See [CONTRIBUTING.md](./CONTRIBUTING.md) to add or change a skill.

## Links

[Website](https://datafor.dev) · [MCP docs](https://datafor.dev/docs/mcp) · [datafor-mcp](https://github.com/Datafor-dev/datafor-mcp) · [Catalogs](https://datafor.dev/catalogs) · [Pricing](https://datafor.dev/pricing) · [Privacy](https://datafor.dev/privacy)

## License

[MIT](./LICENSE). datafor.dev is an independent startup based in Tallinn, Estonia.

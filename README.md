# US state LLC and C-corp fees, all 50 states and DC

What every US state charges to form an LLC or a C-corporation and to keep it each year, with each fee quoted word for word from the state's own page (its Secretary of State, Division of Corporations or tax department) and the day it was read. Last read: 2026-11-30.

Maintained by [LLCformation.Now](https://llcformation.now/?utm_source=github&utm_medium=dataset), which adds these fees up with a registered agent, the EIN and Form 5472 for founders who live outside the US, state by state.

## Files

- `state-fees.csv`: one row per state with the LLC and C-corp filing fee, the yearly state fees, the state's year one, whether every fee is confirmed, the day it was read and the state's page on LLCformation.Now.
- `state-fees.json`: the same, with each fee's own words (`quote`), the official page it was read on (`source_url`), what it is for, and when it is owed only in some cases (`owed_only_if`).

## What "year one" means here

The state's year one is its filing fee, any filing due right after it, and one year of its report and of any minimum tax owed whatever the company earns. A report due every two years counts at half. A fee owed only in some cases (income above a threshold, for example) is listed but not added. A fee no official page we could read states is `null`, and that state is never counted as complete. Not complete today: New Mexico, New York (New York's newspaper publication is priced by the papers, not the state).

## The lowest state year one for an LLC

| State | To file | Each year | State's year one |
|---|---|---|---|
| [Arizona](https://llcformation.now/states/arizona?utm_source=github&utm_medium=dataset) | $50 | $0 | $50 |
| [Mississippi](https://llcformation.now/states/mississippi?utm_source=github&utm_medium=dataset) | $50 | $0 | $50 |
| [Missouri](https://llcformation.now/states/missouri?utm_source=github&utm_medium=dataset) | $50 | $0 | $50 |
| [Kentucky](https://llcformation.now/states/kentucky?utm_source=github&utm_medium=dataset) | $40 | $15 | $55 |
| [Hawaii](https://llcformation.now/states/hawaii?utm_source=github&utm_medium=dataset) | $50 | $12.50 | $62.50 |
| [Iowa](https://llcformation.now/states/iowa?utm_source=github&utm_medium=dataset) | $50 | $15 | $65 |
| [Montana](https://llcformation.now/states/montana?utm_source=github&utm_medium=dataset) | $35 | $35 | $70 |
| [Colorado](https://llcformation.now/states/colorado?utm_source=github&utm_medium=dataset) | $50 | $25 | $75 |
| [Michigan](https://llcformation.now/states/michigan?utm_source=github&utm_medium=dataset) | $50 | $25 | $75 |
| [Utah](https://llcformation.now/states/utah?utm_source=github&utm_medium=dataset) | $59 | $18 | $77 |

## The states founders abroad pick most

| State | LLC to file | LLC each year | LLC year one | C-corp year one |
|---|---|---|---|---|
| [Wyoming](https://llcformation.now/states/wyoming?utm_source=github&utm_medium=dataset) | $100 | $60 | $160 | $160 |
| [Florida](https://llcformation.now/states/florida?utm_source=github&utm_medium=dataset) | $125 | $138.75 | $263.75 | not confirmed |
| [Texas](https://llcformation.now/states/texas?utm_source=github&utm_medium=dataset) | $300 | $0 | $300 | $300 |
| [Delaware](https://llcformation.now/states/delaware?utm_source=github&utm_medium=dataset) | $110 | $400 | $510 | $334 |
| [Nevada](https://llcformation.now/states/nevada?utm_source=github&utm_medium=dataset) | $225 | $350 | $575 | $725 |
| [California](https://llcformation.now/states/california?utm_source=github&utm_medium=dataset) | $90 | $810 | $900 | $925 |

These are the state's own fees only. A founder abroad also pays a registered agent in the state every year, and a single-member LLC owned by a non-US person files Form 5472 with a pro forma Form 1120 every year. [The calculator](https://llcformation.now/?utm_source=github&utm_medium=dataset) adds them up for any state.

## What the formation services charge

Each service's plan, registered agent, EIN without an SSN and Form 5472, in its own words, with what a Wyoming LLC and a Delaware C-corp come to with it: [us-llc-formation-services-prices](https://github.com/founden-bot/us-llc-formation-services-prices).

## Which state, and LLC or C-corp

- [Which state costs least to keep](https://llcformation.now/best-state-for-llc-non-resident?utm_source=github&utm_medium=dataset): every state whose fees are all confirmed, ranked by what an LLC pays it over five years, for a founder who lives outside the US. Arizona's $0 a year comes with a newspaper notice when the registered agent's street address is outside Maricopa or Pima County (its Corporation Commission's own filing instructions).
- [LLC or C-corp from abroad](https://llcformation.now/llc-vs-c-corp?utm_source=github&utm_medium=dataset): what each costs the state, and what each files with the IRS, in the IRS's own words.

## In other languages

Every state's page and the same ranking, in the reader's language:

- Español: [mejor estado para abrir una LLC](https://llcformation.now/es/mejor-estado-para-abrir-llc?utm_source=github&utm_medium=dataset), [una LLC en Nuevo México](https://llcformation.now/es/estados/new-mexico?utm_source=github&utm_medium=dataset), [en Wyoming](https://llcformation.now/es/estados/wyoming?utm_source=github&utm_medium=dataset), [en Florida](https://llcformation.now/es/estados/florida?utm_source=github&utm_medium=dataset)
- Português: [melhor estado para abrir LLC](https://llcformation.now/pt/melhor-estado-para-abrir-llc?utm_source=github&utm_medium=dataset), [uma LLC na Flórida](https://llcformation.now/pt/estados/florida?utm_source=github&utm_medium=dataset), [em Wyoming](https://llcformation.now/pt/estados/wyoming?utm_source=github&utm_medium=dataset)
- Deutsch: [bester Bundesstaat für eine US-LLC](https://llcformation.now/de/bester-bundesstaat-fuer-us-llc?utm_source=github&utm_medium=dataset), [LLC in Wyoming](https://llcformation.now/de/bundesstaaten/wyoming?utm_source=github&utm_medium=dataset), [in Delaware](https://llcformation.now/de/bundesstaaten/delaware?utm_source=github&utm_medium=dataset)
- Français : [meilleur État pour créer une LLC](https://llcformation.now/fr/meilleur-etat-pour-creer-une-llc?utm_source=github&utm_medium=dataset), [une LLC dans le Wyoming](https://llcformation.now/fr/etats/wyoming?utm_source=github&utm_medium=dataset), [en Floride](https://llcformation.now/fr/etats/florida?utm_source=github&utm_medium=dataset)
- 中文: [哪个州最适合注册LLC](https://llcformation.now/zh/zui-shihe-zhuce-llc-de-zhou?utm_source=github&utm_medium=dataset), [在怀俄明州注册LLC](https://llcformation.now/zh/zhou/wyoming?utm_source=github&utm_medium=dataset), [没有SSN如何申请EIN](https://llcformation.now/zh/meiyou-ssn-shenqing-ein?utm_source=github&utm_medium=dataset)
- Türkçe: [LLC için en iyi eyalet](https://llcformation.now/tr/llc-icin-en-iyi-eyalet?utm_source=github&utm_medium=dataset), [Wyoming LLC kurma maliyeti](https://llcformation.now/tr/eyaletler/wyoming?utm_source=github&utm_medium=dataset), [SSN olmadan EIN](https://llcformation.now/tr/ssn-olmadan-ein?utm_source=github&utm_medium=dataset)
- العربية: [أفضل ولاية لتأسيس شركة LLC](https://llcformation.now/ar/afdal-wilaya-li-tasis-llc?utm_source=github&utm_medium=dataset)، [تأسيس شركة LLC في ولاية وايومنغ](https://llcformation.now/ar/wilayat/wyoming?utm_source=github&utm_medium=dataset)

## Updates

State fees change (Wyoming's schedule took effect 1 July 2026, Delaware's LLC tax rose to $400). Each state is read again at least monthly, and this repository follows.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit "LLCformation.Now (llcformation.now)".

LLCformation.Now compares published fees and prices. It is not a law firm, an accountant or a registered agent, and nothing here is legal or tax advice. It earns referral fees from some formation services; this data holds no service prices.

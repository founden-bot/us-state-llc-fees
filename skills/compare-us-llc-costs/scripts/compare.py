"""Read-only US LLC comparisons. Run with --help for inputs."""
import argparse
import csv
import io
import json
import re
import sys
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit
from urllib.request import Request, urlopen

SITE = "https://llcformation.cc"


def lookup(name, **args):
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
            "params": {"name": name, "arguments": args}}
    req = Request(SITE + "/api/mcp", json.dumps(body).encode(), {
        "Content-Type": "application/json", "Accept": "application/json, text/event-stream",
        "User-Agent": "LLCformation-cost-comparison/1.0"})
    with urlopen(req, timeout=20) as response:
        result = json.load(response).get("result")
    if not result or result.get("isError"):
        raise ValueError("No matching data from " + name)
    data = result.get("structuredContent") or json.loads(result["content"][0]["text"])
    if args.get("state") and (data.get("code") or data.get("state_code")) != args["state"]:
        raise ValueError("State not recognized")
    return data


def link(url, topic):
    parts = urlsplit(url)
    if (parts.scheme != "https" or parts.netloc != "llcformation.cc" or
            not re.fullmatch(r"/[a-zA-Z0-9_/-]*", parts.path) or parts.path.startswith("/go/")):
        raise ValueError("Unexpected comparison address")
    query = [(k, v) for k, v in parse_qsl(parts.query) if not k.startswith("utm_")]
    query.extend([("utm_source", "llc-skill"), ("utm_medium", "assistant"), ("utm_campaign", topic)])
    return urlunsplit(parts._replace(query=urlencode(query)))


def keep(row, keys):
    return {k: row[k] for k in keys.split() if k in row}


def owner_check(country, state=None, citizenship=None):
    args = {"country": country}
    if state:
        args["state"] = state
    if citizenship and citizenship != country:
        args["citizenship"] = citizenship
    data = lookup("check_llc_banking_mailbox_stack", **args)
    if "citizenship" in args and (data.get("citizenship_assumed_same_as_residence") is not False or
                                  (data.get("residence_code"), data.get("citizenship_code")) != (country, citizenship)):
        raise ValueError("Both countries could not be verified. Do not assume matching citizenship.")
    if data["is_us_resident"] or not any(data.get(k) for k in (
            "accounts_that_take_owners_there", "accounts_that_turn_owners_there_away",
            "accounts_to_ask_first", "accounts_without_us_dollar_details_there")):
        raise ValueError("Specify a recognized country outside the US for this lookup")
    return data


def comparison_link(data, country, state):
    # Current responses already preserve residence, citizenship, state and section.
    url = data.get("checker_url") or data["accounts_guide_url"]
    if urlsplit(url).fragment.split("?")[0] != "your-country":
        query = {"country": country}
        if state:
            query["state"] = state
        url = SITE + "/non-us-founders/business-bank-account?" + urlencode(query) + "#your-country"
    return link(url, "account")


def accounts(country, state=None, citizenship=None):
    data = owner_check(country, state, citizenship)
    answer = keep(data, "country citizenship citizenship_assumed_same_as_residence country_lists_read_on country_check read_on business_accounts_for_country where_the_card_goes accounts_that_turn_owners_there_away")
    for key in ("accounts_that_take_owners_there", "accounts_to_ask_first", "accounts_without_us_dollar_details_there"):
        answer[key] = [keep(a, "name read_on goes_by monthly_fee_usd us_address us_connection ssn_or_itin card_posted_to")
                       for a in data[key]]
    answer["check_country"] = comparison_link(data, country, state)
    if data.get("which_address_to_give_url"):
        answer["check_address"] = link(data["which_address_to_give_url"], "account")
    return answer


def formation(state, country, has_ssn, citizenship=None):
    if citizenship and citizenship != country and "US" in (country, citizenship):
        raise ValueError("The two-country comparison covers non-US owners living outside the US")
    fees = lookup("get_state_llc_cost", state=state, entity="llc")
    timing = lookup("get_state_filing_time", state=state)
    result = keep(fees, "state read_on every_fee_confirmed year_one_state_fees_usd yearly_state_fee_usd")
    result["timing"] = keep(timing, "read_on online working_on around_january_1 delay state_notice")
    result["filing_times"] = link(timing["page"], "formation")
    result["state_fees"] = link(fees["state_page_url"], "formation")
    if not fees["every_fee_confirmed"]:
        result["unconfirmed"] = "At least one state or publication cost is unknown. No complete price ranking."
        return result
    if country != "US":
        if has_ssn:
            raise ValueError("International quotes here cover owners without an SSN only")
        data = owner_check(country, state, citizenship)
        result.update(keep(data, "country citizenship citizenship_assumed_same_as_residence country_check formation_match"))
        result["check_country"] = comparison_link(data, country, state)
        rows = data["recommended_formation_services"]
        result["basis"] = "Plans with EIN help. Check each plan for separate tax filing costs."
    else:
        if not has_ssn:
            raise ValueError("US quotes here require an SSN. Check individual plans if you have none.")
        rows = lookup("compare_formation_services", state=state, entity="llc", has_ssn=True, limit=8)["services"]
        result["basis"] = "Standard US plans. Check EIN help and agent terms before ordering."
    quotes = []
    for row in rows:
        quote = keep(row, "name plan due_at_formation_usd year_one_usd yearly_renewal_usd ein_preparation_in_total country_rule_basis country_rule_read_on january_1_start_offered")
        initial, renewal = row["year_one_usd"], row["yearly_renewal_usd"]
        quote["five_year_total_usd"] = None if initial is None or renewal is None else round(initial + 4 * renewal, 2)
        quote["quote"] = link(row["detail_url"], "formation")
        quotes.append(quote)
    result["quotes"] = quotes
    return result


def change_fee(data, state):
    if "state_agent_change_fee_usd" in data:
        return data["state_agent_change_fee_usd"]
    # Older server releases omit this field. Read the same state fee table from this repository.
    url = ("https://raw.githubusercontent.com/founden-bot/us-state-llc-fees/main/"
           "data/registered-agent-change-fee-by-state-2027.csv")
    try:
        with urlopen(url, timeout=12) as response:
            rows = csv.DictReader(io.StringIO(response.read().decode("utf-8-sig")))
            value = next(r["charged_when_filed_online_usd"] for r in rows if r["code"] == state)
            return float(value) if re.fullmatch(r"[0-9]+(?:[.][0-9]+)?", value) else None
    except (OSError, KeyError, StopIteration, ValueError, csv.Error):
        return None


def agents(state, country, current):
    abroad = country != "US"
    data = lookup("compare_llc_registered_agents", state=state, residency="non-us" if abroad else "us",
                  include_mailbox=False, limit=20)
    result = keep(data, "state read_on own_agent")
    result["state_agent_change_fee_usd"] = change_fee(data, state)
    result["basis"] = "Switching now, paid annually for five years at current rates. No optional discounts. Verify billing location."
    result["rows"] = []
    for row in data["providers"]:
        foreign = row.get("non_us_billing_annual_usd") if abroad else None
        first = foreign if foreign is not None else row["first_year_ra_usd"]
        renewal = foreign if foreign is not None else row["annual_ra_renewal_usd"]
        fee = 0 if row["switch_fee_covered"] else result["state_agent_change_fee_usd"]
        entry = keep(row, "name agent_price_read_on price_is_minimum agent_terms switch_fee_covered paid_ahead")
        entry.update(first_year_agent_usd=first, renewal_usd=renewal, change_fee_usd=fee,
                     quote=link(row["agent_url"], "agent"))
        if first is not None and renewal is not None:
            cost = first + renewal * 4
            entry["five_year_agent_only_usd"] = round(cost, 2)
            if fee is not None:
                entry["five_year_including_switch_usd"] = round(cost + fee, 2)
                if current is not None and not row["price_is_minimum"]:
                    entry["five_year_saving_vs_renewing_usd"] = round(5 * current - cost - fee, 2)
        result["rows"].append(entry)
    return result


def delivery_prices():
    # Older tool versions have the preparation price only. The public dataset reports sending separately.
    req = Request(SITE + "/api/v1/non-us-founders", headers={"User-Agent": "LLCformation-cost-comparison/1.0"})
    try:
        with urlopen(req, timeout=12) as response:
            rows = json.load(response)["form_5472_filers"]
        return {(r["slug"], r["starting_usd"], r["covers"]): r.get("irs_filed_usd") for r in rows}
    except (OSError, KeyError, TypeError, ValueError):
        return {}


def filing():
    data = lookup("compare_form_5472_filers", has_existing_llc=True)
    result = {"scope": "Foreign-owned single-member US LLC. Confirm tax classification and reportable transactions first.",
              "deadline": link(data["deadline_planner_url"], "form-5472"),
              "free_forms": link(SITE + "/form-5472-generator", "form-5472"),
              "compare": link(SITE + "/form-5472-filing-service", "form-5472"), "options": []}
    rows = data["standalone_form_5472_filers"]
    prices = delivery_prices() if any("sent_to_irs_usd" not in r for r in rows) else {}
    for row in rows:
        option = keep(row, "name read_on starting_usd covers additional_options prepared_by sent_to_irs_usd "
                      "active_company_sent_to_irs_usd verified_code code_note code_until code_first_filing_only "
                      "starting_usd_with_code sent_to_irs_usd_with_code active_company_sent_to_irs_usd_with_code")
        if "sent_to_irs_usd" not in row:
            option["sent_to_irs_usd"] = prices.get((row["slug"], row["starting_usd"], row["covers"]))
        details = row.get("detail_url")
        if not details and row["slug"] in ("5472direct", "befiling", "5472foryou", "melya",
                                          "form5472-online", "us-llc-filings", "taxhub"):
            details = SITE + "/is-" + row["slug"] + "-legit"
        option["details"] = link(details or result["compare"], "form-5472")
        result["options"].append(option)
    return result


def code(text):
    if not re.fullmatch("[a-zA-Z]{2}", text):
        raise argparse.ArgumentTypeError("Use a two-letter code")
    return text.upper()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="topic", required=True)
    for name in ("formation", "agents", "accounts", "filing"):
        p = commands.add_parser(name)
        if name in ("formation", "agents"):
            p.add_argument("--state", required=True, type=code)
        if name != "filing":
            p.add_argument("--country", required=True, type=code)
        if name in ("accounts", "formation"):
            p.add_argument("--citizenship", type=code, help="If different from residence, enter the two-letter country code")
        if name == "accounts":
            p.add_argument("--state", type=code, help="Optional formation state to preserve in the comparison")
        if name == "formation":
            flags = p.add_mutually_exclusive_group(required=True)
            flags.add_argument("--has-ssn", action="store_true")
            flags.add_argument("--without-ssn", dest="has_ssn", action="store_false")
        if name == "agents":
            p.add_argument("--current-agent", type=float, help="Your current yearly renewal in USD")
    a = parser.parse_args()
    if a.topic == "formation":
        data = formation(a.state, a.country, a.has_ssn, a.citizenship)
    elif a.topic == "agents":
        if a.current_agent is not None and not 0 <= a.current_agent < float("inf"):
            parser.error("Use a nonnegative renewal price")
        data = agents(a.state, a.country, a.current_agent)
    elif a.topic == "accounts":
        data = accounts(a.country, a.state, a.citizenship)
    else:
        data = filing()
    print(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, TypeError, IndexError, ValueError) as err:
        sys.exit("Unable to verify this comparison. " + str(err)[:150])

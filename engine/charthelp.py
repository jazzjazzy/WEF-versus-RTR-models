"""The longer description behind each chart's question mark on the dashboard.

Each chart keeps its one short line under the title. Resting the pointer on the "?" beside the title
(or tapping it) shows the description here: what the chart counts, what its words mean, where the
numbers come from, and what to look for. The researcher asked for it on 25 November 2026, after
"Invented needs" on "Firms by need" meant nothing without the rules behind it.

Every description was written from the code that makes the measure (engine/metrics.py and the
functions it calls), not from memory. Numbers given are as the model ships; a run with a dial changed
by --set uses its own value. `help_for` returns a list of paragraphs, or an empty list for a chart
it does not know, which a test catches.
"""

from __future__ import annotations

LINES = ("Each point on a line is the average of a quarter, 13 weeks; the last point is the final week itself.")
CLASS_LINES = ("Each line is one group: everyone, the owner class, the working class, and the out of work "
               "(see Head count for who is in each). A line is averaged over the people in that group, week "
               "by week, then over the quarter. A break in a line means the group had nobody in it that "
               "quarter, and the chart says so.")


def _classes(cfg: dict) -> dict[str, list[str]]:
    rtr = cfg.get("world") == "rtr"
    cutoff = cfg.get("happy_cutoff", 0.5)
    fail = 100 * cfg.get("failure_unhappy_share", 0.9)
    return {
        "Share unhappy": [
            f"The share of each group whose wellbeing is below {cutoff:g}. Wellbeing is a score from 0 to 1 "
            "made of security, needs met and condition (see Wellbeing).",
            f"The town fails the first week that {fail:.0f}% of everyone is unhappy, the marked line. A run "
            "stops there.",
            "What to look for: the out of work line usually sits near 100%, because someone out of work for "
            "long loses their security, and security is half of wellbeing. When the working class line starts "
            "to climb, the town is close to the end.",
            CLASS_LINES,
        ],
        "Security": [
            "How safe a person feels about the weeks ahead, from 0 to 1. Each week it moves toward a target "
            "worked out from four things (as the model ships):",
            "Income against bills, 40%: what comes in a week against what their basics cost. Income at 60% "
            "of their basics or less scores nothing; at 120% or more it scores in full. "
            "Savings, 30%: their cash, plus what the bank would still lend them, against 26 weeks of basics. "
            "A position, 30%: they have a job, or live on dividends" + (", or their side hustle "
            "brings in at least half their basics" if rtr else "") + ". Debt, taken off up to 15%: their personal loan against "
            "what they could borrow.",
            "It falls fast and recovers slowly: each week it closes 12% of the gap when the target is lower "
            "(more for people who mind losses more), and only 4% when it is higher. Blows land on it at once: "
            "losing a job or a home takes 0.20 off, a missed payment 0.05.",
            CLASS_LINES,
        ],
        "Wellbeing": [
            "The score that decides who is happy, from 0 to 1: half security, three tenths needs met, and "
            "one fifth the condition of their home and appliances (0.5, 0.3 and 0.2, as the model ships).",
            f"A person is happy at {cutoff:g} or more, the marked line, and unhappy below it.",
            "Because security is half the score, and someone out of work for long has very little security, "
            "a person long out of work is unhappy however well fed and housed they are.",
            CLASS_LINES,
        ],
        "Needs met": [
            "How much of what a person needs they actually had that week, from 0 to 1. Each need carries a "
            "weight: food 0.40, housing 0.35, appliances 0.15, entertainment 0.10.",
            "An invented need (a new thing to buy that someone thought up, such as health or education) "
            "adds 0.08 for anyone who holds it, or has held it in the past year and could still buy it. "
            "After a year without it, it stops being missed.",
            "So 1 means they had everything they count as needing; someone with food and a home but no "
            "appliances or entertainment scores 0.75.",
            CLASS_LINES,
        ],
        "Condition of home and appliances": [
            "The state of the home a person lives in and the appliance set they use, from 1 (new) to 0 "
            "(worn out), averaged over the two. Someone with no home, or no appliance set, scores 0 for it.",
            "Things wear each week and are kept up by whoever is responsible: the landlord or appliance firm "
            "for what is rented, the owner for what is owned. A firm short of profit does less upkeep (see "
            "Upkeep and condition).",
            CLASS_LINES,
        ],
        "Weekly income": [
            "What a person expects to receive in a week: their pay, plus the dividends of the last four "
            "quarters spread over 52 weeks.",
            *(["It also counts the rent from homes they let that have a tenant, and what their "
               "side hustle made a week over the last quarter."] if rtr else []),
            "This is the average of the group, so a few people with large dividends lift the owner class line "
            "a long way.",
            CLASS_LINES,
        ],
        "Cash held": [
            "The cash of the middle person in each group: half the group holds more, half less. The middle "
            "is used, not the average, because a few founders hold most of the money and would pull an "
            "average far above what a typical person has.",
            "Cash is money in hand. Shares, homes and appliances are not counted.",
            CLASS_LINES,
        ],
        "Debt to the bank": [
            "The personal loans a group owes the bank, divided by the people in it. Personal loans are what "
            "people borrow to keep paying for food and a home when their cash runs short.",
            *(["Loans against homes are not in this chart; they have one of their own."] if rtr else []),
            CLASS_LINES,
        ],
        "Planning horizon": [
            "How many weeks ahead a person is effectively planning. Each person has a natural horizon, set "
            "when they arrive (the middle person two years, the range 4 weeks to 10 years). Insecurity cuts "
            "it: at full security they plan their full horizon, at none only a tenth of it.",
            "It matters because it decides how big a cushion of savings they want, and how they value shares. "
            "A falling line means people are living closer to week to week.",
            CLASS_LINES,
        ],
        "Head count": [
            "How many people are in each group, worked out again every week by what each person does:",
            "Owner class: runs a firm or is one of its executives, founded a firm still trading, holds half "
            "or more of a firm's shares, or has no job and lives on dividends that cover a year of their bills. "
            "Working class: on a firm's staff, drawing a wage, shares or not" + ("; and someone "
            "with no job whose side hustle brings in at least half their basics" if rtr else "") + ". Out of work: everyone else.",
            "This line is a plain average of the weekly count over each quarter.",
        ],
        "Share of all shares held": [
            "How the value of every share in town is split between the three classes, at each firm's share "
            "price. The three lines add up to 100%.",
            "What to look for: in both worlds the owner class holds nearly all shares from the start, "
            "because the founders own their firms outright.",
            LINES,
        ],
    }


def _town(cfg: dict) -> dict[str, list[str]]:
    rtr = cfg.get("world") == "rtr"
    out = {
        "Prices against wages": [
            "Two lines that both start at 100. The cost of the basket is the four base needs (food, housing, "
            "appliances, entertainment) at the cheapest price anyone offers, against what they cost at the "
            "start ($880 a week as the model ships). The staff wage is what the town's staff are paid on "
            "average, against the wage outside town ($1,000 a week).",
            "A firm reviews its price every quarter. If its profit falls short of what its shareholders "
            "expect, it raises its price by 3%. It never lowers it. So the basket line can only go up while "
            "the same firms trade; it can fall only when a cheaper seller appears.",
            "When the basket line climbs above the wage line, a week's pay buys less of what a person needs.",
            LINES,
        ],
        "Prices of the four needs": [
            "The cheapest price on offer for each base need, with its starting price as 100: food $400, "
            "housing $330, appliances $55 and entertainment $95 a week, as the model ships.",
            "If nobody sells a need for a while, it keeps its last price, so a firm closing does not make "
            "the basket look cheaper." + (" A neighbour's side hustle with room for "
                                           "another customer counts as on offer too." if rtr else ""),
            "Prices move up when firms fall short of their profit target and never come down (see Prices "
            "against wages). A line that climbs steeply is a need whose firms have been losing customers.",
            LINES,
        ],
        "Firms by need": [
            "How many firms were trading at the end of each year, for each need. Each column is one year.",
            "The four base needs are food, housing (landlord firms), appliances (firms that rent out a "
            "fridge, washer and stove as a set) and entertainment.",
            "Invented needs are new things to buy that someone thought up, beyond the four base needs: "
            "health, education, communications, clothing, fitness and so on, named in that order as they "
            "appear. They are services used in town and never sold outside it. Each suits only some people's "
            "tastes (between 30% and 90% of them). When someone founds a firm, there is a 35% chance it sells "
            "a new invented need rather than competing in an old one. This column counts the firms selling "
            "any of them.",
            ("While people are having ideas of their own, founders of firms do not invent: "
             "new needs come from people, sold as side hustles, and those side hustles are not counted here "
             "(see Side hustles)." if rtr else
             "Transport is not counted here: it is a need of its own, which a founder starts when distance "
             "keeps people from jobs and shops (see the map section)."),
        ],
        "Out of work, destitute, homeless": [
            "Three counts, each as a share of everyone in town.",
            "Out of work: people in the out of work class. They have no job, do not live on dividends" + (", and "
            "have no side hustle bringing in at least half their basics" if rtr else "") + ".",
            "Destitute: people with no job and no other living (no dividends that cover their bills" + (", no side "
            "hustle that pays its way" if rtr else "") + "), who hold no shares they could sell, and whose cash is less than one "
            "week of food and housing. It is about having nothing to fall back on, not about having a home: "
            "someone can be destitute while still in their home this week.",
            "Homeless: people with no home to live in. Someone put out of their home can still have a job.",
            LINES,
        ],
        "Ownership concentration": [
            "How unequally things are held among all the town's people, counting those who hold nothing.",
            "Top tenth's share of all shares: rank everyone by the value of the shares they hold; the line "
            "is the share of the total held by the top tenth. Top tenth's share of all cash: the same, for "
            "cash in hand.",
            "Inequality of share ownership is the Gini measure, scaled 0 to 100: 0 if everyone held the same "
            "value of shares, near 100 if one person held them all.",
            "What to look for: the cash line. Money the town earns flows to the few who own the firms and "
            "stays with them, and this line shows how fast.",
            LINES,
        ],
        "Money in town": [
            "All the cash in town, and who holds it: people, and firms." + (
                " The total also counts the week's takings in side hustles' tills." if rtr else ""),
            "Money is not made in town. It comes in from outside (newcomers' savings, bank loans, what the "
            "outside pays for the town's goods) and leaves (imports, loan repayments, interest). See Money "
            "crossing the town boundary.",
            "Shares, homes and appliances are not money, and are not counted here.",
            LINES,
        ],
        "Money crossing the town boundary": [
            "Every dollar that came into town or left it, added up for each year. There are only these ways "
            "in and out. Money in is drawn above the line, money out below.",
            "In: arrivals' capital (the savings newcomers and founders bring), bank loans (the bank lends "
            "from outside), and exports (what the outside pays for the town's food and goods). "
            "Out: loan repayments, interest (it goes to a federal bank outside, and is never lent on in "
            "town), and imports (materials and goods bought from outside).",
            "If more comes in than goes out in a year, money in town grows by the difference; a test checks "
            "that these add up exactly to the change in Money in town.",
        ],
        "Bank lending": [
            "What is owed to the bank: by firms, and by people on personal loans." + (
                " Loans against homes are in a chart of their own." if rtr else ""),
            "Firms borrow to start up, to build homes and to buy land. People borrow when their cash runs "
            "short of their bills, up to a limit set by their pay.",
            LINES,
        ],
        "Moves between classes": [
            "How many times in each year someone moved up a class (out of work to working, working to owner) "
            "or down one. Moves down are drawn below the line. Class is worked out again every week, so one "
            "person who loses a job and finds another within the year counts once down and once up.",
            "See Head count for who is in each class.",
        ],
        "Jobs": [
            "People employed by the town's firms: staff, who are paid a wage, and executives, who run the "
            "firms. Vacancies are jobs firms wanted to fill and could not.",
            "Firms hire for the work their customers need. Once the town is full, firms need fewer people "
            "than live in it, which is when the out of work line starts to rise." + (
                " People working for a neighbour's small business are not counted here." if rtr else ""),
            LINES,
        ],
        "Homes": [
            "Homes standing in town, and how many have nobody living in them." + (
                " This counts homes people own as well as those landlord firms let." if rtr else ""),
            "What to look for: empty homes beside homeless people (see Out of work, destitute, homeless). "
            "A home stands empty when nobody who needs one can pay its rent.",
            LINES,
        ],
        "Upkeep and condition": [
            "Upkeep firms choose to do: a firm that lets homes or appliance sets decides how much of the "
            "needed upkeep to do, from all of it (1) down to a fifth (0.2). Each quarter it falls short of "
            "its profit target it cuts a step, more if its shareholders look only a short way ahead; each "
            "quarter it meets the target it restores a little. The line is the average over every home and "
            "set the firms hold.",
            "The other two lines are the condition of homes people live in and of appliance sets in use, "
            "from 1 (new) to 0 (worn out)." + (" They include what people own and keep up themselves." if rtr else ""),
            LINES,
        ],
    }
    if rtr and cfg.get("owners_judge_by_what_they_pay"):
        out["Basket against the staff wage"] = [
            "What a week of the four base needs costs, as a share of a week of average staff pay. At 100% "
            "a week's pay covers exactly a week of basics and nothing else.",
            "What people pay: the average, over everyone in town, of what their own basics cost them. "
            "Someone who owns their home counts its upkeep and any loan payment, not a landlord's rent; "
            "someone who owns an appliance set counts its upkeep. Asking prices: the same basket at the "
            "cheapest price firms ask, which is what someone owning nothing would pay.",
            "The gap between the two lines is what owning saves. Firms' asking prices keep rising when they "
            "lose customers, so the asking line can climb far above what people actually pay.",
            LINES,
        ]
    else:
        out["Basket against the staff wage"] = [
            "What a week of the four base needs costs at the cheapest prices on offer, as a share of a week "
            "of average staff pay. At 100% a week's pay covers exactly a week of basics and nothing else.",
            "Above 100%, someone on staff pay cannot meet their basics from their pay and draws on savings "
            "or borrows. Everything here is rented, so this is what everyone pays.",
            LINES,
        ]
    return out


def _owning(cfg: dict) -> dict[str, list[str]]:
    return {
        "Who holds the homes": [
            "Every home standing, split by who holds it. Lived in by their owner: a person owns it and lives "
            "in it. Let by a small landlord: a person owns it and lets it to someone else. Taken back by the "
            "bank: the owner could not keep up their loan, and the bank holds it until it is sold. The rest, "
            "the gap up to the top line, are held by landlord firms.",
            "People own homes by buying them or by building their own.",
            LINES,
        ],
        "What staff are paid and what a newcomer is offered": [
            "Staff paid, on average: what the town's staff are actually paid. The rate for someone taken on "
            "now: the going wage, what a job pays someone hired today.",
            "Staff keep the rate they were taken on at. A firm short of profit, with a queue of people out "
            "of work who would take the job, cuts the rate it offers newcomers instead. So the newcomer line "
            "falls first and the staff line follows slowly, as new people replace old.",
            LINES,
        ],
        "Side hustles": [
            "People selling their own work or what they make, on the side or instead of a job: cooking, "
            "entertainment, repairs, building, or a new thing they thought up. Each person has at most one.",
            "Their customers counts the plans side hustles serve, a bigger plan counting as that many; "
            "people who sell hours of work by the job are not in that count. Grown into small businesses: "
            "side hustles that filled up, had a queue of people wanting to buy, and borrowed to take on staff.",
            LINES,
        ],
        "Owning": [
            "Appliance sets owned: fridge, washer and stove sets people own outright rather than rent "
            "from an appliance firm. Small landlords: people letting out at least one "
            "home they own.",
            LINES,
        ],
        "Loans against homes": [
            "What people owe the bank on homes they have bought or built. A person pays it off week by week; "
            "if they fall too far behind, the bank takes the home back (see Who holds the homes).",
            LINES,
        ],
    }


def _map(cfg: dict) -> dict[str, list[str]]:
    return {
        "The town at the end": [
            "The town's map at the last quarter recorded: 13 by 13 spots (as the model ships). A spot holds a "
            "block of up to eight homes, a firm's premises, or the bank or the broker. One block of distance "
            "is a five-minute walk.",
            "Homes are drawn darker where more of them are let. Point at a spot to see whose it is; the "
            "Table button lists every spot.",
        ],
        "How the map filled": [
            "At the end of each year, how many spots hold homes, how many hold a firm's premises, and how "
            "many are still empty. The spots of the bank and the broker are not in any column.",
            "Land is free until no spot is empty. From then it is bought or leased from whoever holds it, "
            "and the town counts as full.",
        ],
        "The price of land": [
            "What a spot sells for. It stays at nothing while any spot is empty, because until then land is "
            "free. After that, each sale moves the line three tenths of the way toward its price, so it "
            "follows recent sales without jumping with each one. Spots leased rather than sold are not "
            "counted.",
            LINES,
        ],
        "Hours on the road": [
            "Hours a week each person spends travelling: five round trips to work, and trips to the shops "
            "they buy from (twice a week for food, once for entertainment and for each invented need). "
            "Distance is counted in blocks along the grid, five minutes a block on foot.",
            "Someone who pays for a ride goes four times as fast. Time on the road is weighed as money when "
            "people choose a home, a job or a shop.",
            CLASS_LINES,
        ],
        "Share holding transport": [
            "The share of each group paying for a ride from a transport firm.",
            "On foot people go at most six blocks each way, about half an hour. There is no transport until "
            "a founder starts a transport firm, which happens when 20 or more people in a quarter are kept "
            "from a job or a shop by distance (see People turned away by distance).",
            CLASS_LINES,
        ],
        "People turned away by distance": [
            "How many people, in each quarter, could not take a job or get to a shop because it was beyond "
            "a walk. Each person is counted once a quarter for each kind of thing.",
            "From a job also counts people outside town who were offered a job but could find no home within "
            "reach of it. From food is food, the one shop a person cannot do without. From other shops is "
            "everything else.",
            "When the three together reach 20 in a quarter, the town is ready for a transport firm.",
        ],
        "Rent by place": [
            "The average weekly rent of a standard home within three blocks of the middle of the map, and of "
            "one more than a walk (six blocks) from it. A gap means no homes stood there.",
            "A home's rent is its landlord's price times a factor for its spot: up to a quarter more where "
            "every job and shop is within a walk, up to a quarter less where none is, and moved by how "
            "popular the block is.",
            LINES,
        ],
    }


def help_for(title: str, cfg: dict) -> list[str]:
    """The paragraphs behind the question mark on the chart called `title`."""
    for table in (_classes, _town, _owning, _map):
        found = table(cfg).get(title)
        if found:
            return found
    return []

"""Logic for processing parsing and output to main"""

import asyncio
import json
from parsing import parsing
from parsing import ConsoleColors


old_list = []
week_list = []
control_old_name = {}
FILE_PATH = "data.json"


async def start_on_old_list():
    """start_on_old_list."""
    print(ConsoleColors.Warning + "start_on_old_list" + ConsoleColors.Reset)
    new_list = await parsing(20)
    global old_list
    global control_old_name
    old_list = new_list
    control_old_name = {project[0] for project in old_list}
    print(ConsoleColors.Warning + "asyncio.sleep(60)" + ConsoleColors.Reset)
    await asyncio.sleep(60)


def escape_string(string):
    """start_on_old_list."""
    chars_to_replace = "\\_`*{}<>#+-.!|"
    for char in chars_to_replace:
        string = string.replace(char, f"\\{char}").replace(",", "")
    return string


def escape_string_brackets(string):
    """start_on_old_list."""
    chars_to_replace = "()_"
    for char in chars_to_replace:
        string = string.replace(char, "").replace("_", "")
    return string


async def output_console(result_list):
    """output_console."""
    output_list = []
    output_list_tg = []
    amount_count = len(result_list)
    for count in range(amount_count):
        project_name = escape_string_brackets(result_list[count][0])
        project_date = result_list[count][1]
        funding_amount = result_list[count][2]
        funding_round = result_list[count][3]
        twitter_rating = result_list[count][4]
        project_twitter_rating = str(twitter_rating)
        category = result_list[count][5]
        investors_list = result_list[count][6]
        total_investments = result_list[count][7]
        twitter_link = result_list[count][8]
        project_link = result_list[count][9]
        twitterscore_followers = result_list[count][10]
        twitterscore_joined = result_list[count][11]
        twitterscore_arr_tags = result_list[count][12]


        if total_investments == "N/A":
            total_investments = funding_amount

        result = ""
        for investor in investors_list:
            investor_info = f"{investor['name']}: {investor['tier']}; "
            result += investor_info

        result_tg = ""
        for investor in investors_list:
            investor_info_tg = f"[{escape_string_brackets(investor['name'])}](https://cryptorank.io/funds/{investor['slug']}/rounds); "
            result_tg += investor_info_tg

        print("twitterscore_arr_tags")
        print(twitterscore_arr_tags)

        if twitterscore_arr_tags != []:
            result_twitterscore_tg = ""
            for element in twitterscore_arr_tags:
                twitterscore_tg = f"{element}; "
                result_twitterscore_tg += twitterscore_tg
        else:
            result_twitterscore_tg = " "

        output_result = f" **Название проекта:** {project_name}\n**Дата:** {project_date}\n**Сумма финансирования:** {funding_amount}\n**Тип финансирования:** {funding_round}\n**Оценка Twitter:** {project_twitter_rating}\n**Категория проекта:** {category}\n**Всего инвестиций проекта:** {total_investments}\n**Twitter:** <{twitter_link}> \n**Ссылка проекта:** <{project_link}>\n**Инвестора:**\n{result}\n------------------------------------------------\n"
        output_list.append(output_result)
        # output_result_tg = f"Название проекта: {project_name}\nДата {project_date}\nСумма финансирования: {funding_amount}\nТип финансирования:  {funding_round}\n Оценка Twitter:  {project_twitter_rating}\n Категория проекта:  {category}\n Всего инвестиций проекта:  {total_investments}\n Twitter:  <{twitter_link}> \n Ссылка проекта:  <{project_link}>\n Инвестора: {result}\n------------------------------------------------\n"

        # output_result_tg = f"*[{escape_string(project_name)}]({project_link})*\n\n*__FUNDRAISING:__*\n  *Привлекли* {escape_string(funding_amount)}\n  *Всего собрано:* {escape_string(total_investments)}\n  *Этап:* {category}\n  *Инвестора:* _{escape_string(result_tg)}_\n\n*__TWITTER:__*\n  *Twitter Score:* {escape_string(project_twitter_rating)}\n  *Регистрация в твиттере:* {twitterscore_joined}\n  *Подписчиков \\(X\\):* {escape_string(twitterscore_followers)}\n_{escape_string_brackets(result_twitterscore_tg)}_\n \n*Дата:* {project_date}\n\\#Blockchain\\_Infrastructure \n\n* [Main Channel](https://t\\.me/jspralpha) \\| [Admin](https://t\\.me/jasper_b3ll) \\| Место для спонсора*\n"
        output_result_tg = f"*[{escape_string(project_name)}]({project_link})*\n\n*__FUNDRAISING:__*\n  *Привлекли* {escape_string(funding_amount)}\n  *Всего собрано:* {escape_string(total_investments)}\n  *Этап:* {funding_round}\n  *Инвестора:* _{escape_string(result_tg)}_\n\n*__TWITTER:__*\n  *Twitter Score:* {escape_string(project_twitter_rating)}\n  *Регистрация в твиттере:* {twitterscore_joined}\n  *Подписчиков \\(X\\):* {escape_string(twitterscore_followers)}\n_{escape_string_brackets(result_twitterscore_tg)}_\n \n*Дата:* {project_date}\n\\#{category} \n"
        output_list_tg.append(output_result_tg)

    return output_list, output_list_tg


async def control(amount_project):
    """control."""
    amount = amount_project
    new_list = await parsing(amount)
    print(f"project new_list: {new_list}")
    global old_list
    global control_old_name
    new_projects = []

    # new_projects = [['Kelp DAO', '22 May', '$ 9.00M', 'Private Token Sale', 43.0556, 'DeFi', [{'name': 'Laser Digital', 'slug': 'laser-digital', 'tier': 3}, {'name': 'SCB 10X', 'slug': 'scb-10x', 'tier': 5}, {'name': 'Hypersphere Ventures', 'slug': 'hypersphereventures', 'tier': 2}, {'name': 'DWF Labs', 'slug': 'dwf-labs', 'tier': 2}, {'name': 'Draper Dragon', 'slug': 'draper-dragon', 'tier': 2}, {'name': 'GSR', 'slug': 'gsr', 'tier': 3}, {'name': 'HTX Ventures', 'slug': 'huobi-capital', 'tier': 3}, {'name': 'Cypher Capital', 'slug': 'cypher-capital', 'tier': 3}, {'name': 'Digital Asset Capital Management (DACM) ', 'slug': 'digital-asset-capital-management', 'tier': 3}, {'name': 'Sam Kazemian', 'slug': 'sam-kazemian', 'tier': 3}, {'name': 'Scott Moore', 'slug': 'scott-moore', 'tier': 4}, {'name': 'Bankless', 'slug': 'bankless', 'tier': 4}, {'name': 'Marc Zeller', 'slug': 'marc-zeller', 'tier': None}, {'name': 'Amrit Kumar', 'slug': 'amrit-kumar', 'tier': None}, {'name': 'Saurabh Sharma', 'slug': 'saurabh-sharma', 'tier': None}], '$ 9.00M', 'https://twitter.com/KelpDAO', 'https://cryptorank.io/ico/kelp-dao', '86.3K', 'Sep 2023', ['Coinbase 1', 'Galaxy Digital 1', 'IDEO Ventures 1', 'Jump Capital 1', 'Huobi Ventures 3', 'Dragonfly Capital 1', 'Hypersphere 1', 'Social Capital 1', 'Ethereum 4', 'LayerZero 1', 'NFT influencer 24', 'nansen_ai 3']], ['WeatherXM', '22 May', '$ 7.70M', 'Series A', 14.0, 'Blockchain Service', [{'name': 'Faction', 'slug': 'faction', 'tier': 4}, {'name': 'Borderless Capital', 'slug': 'borderless-capital', 'tier': 3}, {'name': 'Protocol Labs', 'slug': 'protocol-labs', 'tier': 3}, {'name': 'Placeholder Ventures', 'slug': 'placeholder-ventures', 'tier': 3}, {'name': 'ConsenSys Mesh', 'slug': 'consensys-mesh', 'tier': 3}, {'name': 'Alumni Ventures Group', 'slug': 'alumni-ventures-group', 'tier': 3}, {'name': 'Arca', 'slug': 'arca', 'tier': 4}, {'name': 'Red Beard Ventures', 'slug': 'redbeardvc', 'tier': 4}, {'name': 'GS Futures', 'slug': 'gs-futures', 'tier': 4}, {'name': 'dlab', 'slug': 'dlab', 'tier': 4}, {'name': 'Metaplanet', 'slug': 'metaplanet', 'tier': 4}, {'name': 'Juan Benet', 'slug': 'juan-benet', 'tier': None}, {'name': 'Eleftherios Diakomichalis', 'slug': 'eleftherios-diakomichalis', 'tier': None}, {'name': 'Placeholder Ventures', 'slug': 'placeholder-ventures', 'tier': 3}, {'name': 'Borderless Capital', 'slug': 'borderless-capital', 'tier': 3}, {'name': 'Protocol Labs', 'slug': 'protocol-labs', 'tier': 3}, {'name': 'ConsenSys Mesh', 'slug': 'consensys-mesh', 'tier': 3}, {'name': 'SOSV', 'slug': 'sosvvc', 'tier': 4}, {'name': 'Metaplanet Holdings', 'slug': 'metaplanetcom', 'tier': 4}], '$ 12.70M', 'https://twitter.com/WeatherXM', 'https://cryptorank.io/ico/weatherxm', '9.36K', 'Apr 2017', ['a16z 1', 'Huobi Ventures 1', 'ParaFi Capital 1', 'Solana 2', 'Ethereum 1', 'NFT influencer 8']], ['Dope Wars Paper', '22 May', 'N/A', 'Strategic', 54.1111, 'N/A', [{'name': '1kx', 'slug': '1kx', 'tier': 2}], 'N/A', 'https://twitter.com/thedopewars', 'https://cryptorank.io/ico/dope-wars-paper', '14.4K', 'Sep 2021', ['a16z 2', 'Animoca Brands 1', 'Arrington Capital 1', 'Coinbase 1', 'Electric Capital 1', 'Galaxy Digital 1', 'eGirl Capital 1', 'Dragonfly Capital 2', 'Variant 2', 'CMS Holdings 1', 'Huobi Ventures 1', 'Sino Global Capital 1', 'StarkWare 6', 'Aptos 1', 'Cosmos 1', 'Ethereum 1', 'Solana 1', 'NFT influencer 14', 'NFT 5', 'nansen_ai 1']], ['StripChain', '22 May', '$ 10.00M', 'Undisclosed', 'N/A', 'Blockchain Infrastructure', [{'name': 'Sora Ventures', 'slug': 'sora-ventures', 'tier': 4}, {'name': 'Shima Capital', 'slug': 'shima-capital', 'tier': 2}, {'name': 'Mechanism Capital', 'slug': 'mechanism-capital', 'tier': 2}, {'name': 'Hypersphere Ventures', 'slug': 'hypersphereventures', 'tier': 2}, {'name': 'Ascensive Assets', 'slug': 'ascensiveassets', 'tier': 2}, {'name': 'Santiago R. Santos', 'slug': 'santiago-santos', 'tier': 3}, {'name': 'Ryan Selkis', 'slug': 'ryan-selkis', 'tier': 3}, {'name': 'Hyperithm', 'slug': 'hyperithm', 'tier': 4}, {'name': 'Stephane Gosselin', 'slug': 'stephane-gosselin', 'tier': None}], '$ 10.00M', 'https://twitter.com/Stripchain', 'https://cryptorank.io/ico/stripchain', '15.1K', 'Apr 2024', ['Mechanism Capital 1']], ['Blockless', '21 May', '$ 5.00M', 'Seed', 18.5, 'Blockchain Service', [{'name': 'M31 Capital', 'slug': 'm31-capital', 'tier': 4}, {'name': 'MH Ventures', 'slug': 'mh-ventures', 'tier': 3}, {'name': 'Interop', 'slug': 'interop', 'tier': 4}, {'name': 'No Limit Holdings', 'slug': 'no-limit-holdings', 'tier': 5}, {'name': 'Plassa Capital', 'slug': 'plassa-capital', 'tier': 5}, {'name': 'NGC Ventures', 'slug': 'ngc-ventures', 'tier': 3}, {'name': 'MH Ventures', 'slug': 'mh-ventures', 'tier': 3}, {'name': 'Interop', 'slug': 'interop', 'tier': 4}, {'name': 'No Limit Holdings', 'slug': 'no-limit-holdings', 'tier': 5}, {'name': 'Plassa Capital', 'slug': 'plassa-capital', 'tier': 5}], '$ 8.00M', 'https://twitter.com/theblockless', 'https://cryptorank.io/ico/blockless', '7.7K', 'Mar 2022', ['binance 1', 'Huobi Ventures 2', 'CoinFund 1', 'Mechanism Capital 1', 'Sino Global Capital 1', 'Cosmos 1', 'Solana 1', 'nansen_ai 2', 'Coingecko 1', 'NFT influencer 1']], ['Aevo', '21 May', 'N/A', 'Undisclosed', 148.2222, 'N/A', [{'name': 'Binance Labs', 'slug': 'binance-labs', 'tier': 1}, {'name': 'Pantera Capital', 'slug': 'pantera-capital', 'tier': 1}], 'N/A', 'https://twitter.com/aevoxyz', 'https://cryptorank.io/ico/aevo', '125K', 'Sep 2022', ['Coinbase 8', 'binance 3', 'eGirl Capital 3', 'Delphi Digital 1', 'Electric Capital 1', 'Galaxy Digital 1', 'Paradigm 1', 'Dragonfly Capital 6', 'Variant 3', 'CMS Holdings 2', 'CoinFund 2', 'Sino Global Capital 2', 'Huobi Ventures 1', 'Mechanism Capital 1', 'ParaFi Capital 1', 'Solana Ventures 1', 'The Spartan Group 1', 'Solana 7', 'Aptos 4', 'Ethereum 4', 'Cosmos 3', 'Polkadot 1', 'StarkWare 1', 'NFT influencer 82', 'nansen_ai 11', 'Coingecko 1', 'NFT 1']], ['Bitski', '21 May', 'N/A', 'M&A', 127.1111, 'NFT', [{'name': 'Phantom', 'slug': 'phantom', 'tier': 3}, {'name': 'Andreessen Horowitz (a16z)', 'slug': 'andreessen-horowitz', 'tier': 1}, {'name': 'Galaxy', 'slug': 'galaxy-digital', 'tier': 1}, {'name': 'Kindred Ventures', 'slug': 'kindred-ventures', 'tier': 4}, {'name': 'Marcy Venture Partners', 'slug': 'marcy-venture', 'tier': 4}, {'name': 'Asia Alpha', 'slug': 'asia-alpha', 'tier': 4}, {'name': 'Galaxy Interactive', 'slug': 'galaxy-interactive', 'tier': 3}, {'name': 'Coinbase Ventures', 'slug': 'coinbase-ventures', 'tier': 1}, {'name': 'Galaxy', 'slug': 'galaxy-digital', 'tier': 1}, {'name': 'Winklevoss Capital', 'slug': 'winklevoss-capital', 'tier': 3}, {'name': 'Robert Leshner', 'slug': 'rleshner', 'tier': 3}, {'name': 'Kindred Ventures', 'slug': 'kindred-ventures', 'tier': 4}, {'name': 'SV Angel', 'slug': 'sv-angel', 'tier': 3}, {'name': 'Founders Fund', 'slug': 'founders-fund', 'tier': 3}, {'name': 'Social Capital', 'slug': 'social-capital', 'tier': 3}, {'name': 'Village Global', 'slug': 'village-global', 'tier': 4}, {'name': 'Signia Venture', 'slug': 'signia-venture', 'tier': 4}], '$ 22.30M', 'https://twitter.com/bitski', 'https://cryptorank.io/ico/bitski', '33.8K', 'May 2018', ['Coinbase 7', 'a16z 4', 'Animoca Brands 2', 'Delphi Digital 2', 'Fabric Ventures 1', 'Multicoin Capital 1', 'Paradigm 1', 'Sfermion 1', 'CoinFund 2', 'Dragonfly Capital 1', 'Mechanism Capital 1', 'Metapurse 1', 'Sino Global Capital 1', 'Solana Ventures 1', 'YGG Ventures 1', 'Ethereum 3', 'Aptos 1', 'NFT influencer 29', 'NFT 15', 'FTX 1']], ['Coinfirm', '21 May', 'N/A', 'M&A', 45.7222, 'Blockchain Service', [{'name': 'Lukka', 'slug': 'lukka', 'tier': 3}, {'name': 'Middlegame Ventures', 'slug': 'middlegame-ventures', 'tier': 3}, {'name': 'SIX FinTech Ventures', 'slug': 'six-fintech-ventures', 'tier': 3}, {'name': 'Avaloq', 'slug': 'avaloq', 'tier': 3}, {'name': 'Mission Gate', 'slug': 'mission-gate', 'tier': 4}, {'name': 'Middlegame Ventures', 'slug': 'middlegame-ventures', 'tier': 3}, {'name': 'Bird Capital', 'slug': 'bird-capital', 'tier': 5}, {'name': 'NKB Ventures', 'slug': 'nbk-ventures', 'tier': 3}, {'name': 'Blockchain Valley Ventures', 'slug': 'blockchainvv', 'tier': 4}, {'name': 'Alfabeat', 'slug': 'alfabeat', 'tier': 4}, {'name': 'Gauss Ventures', 'slug': 'gauss-ventures', 'tier': 4}], '$ 14.38M', 'https://twitter.com/coinfirm_io', 'https://cryptorank.io/ico/coinfirm', '17.7K', 'Nov 2015', ['Coinbase 1', 'binance 1', 'eGirl Capital 1', 'Sino Global Capital 1', 'The Spartan Group 1', 'Ethereum 3', 'Solana 1', 'NFT influencer 2', 'nansen_ai 2']], ['Farcaster', '21 May', '$ 150.00M', 'Series A', 393.6667, 'Social', [{'name': 'Paradigm', 'slug': 'paradigm', 'tier': 1}, {'name': 'Andreessen Horowitz (a16z)', 'slug': 'andreessen-horowitz', 'tier': 1}, {'name': 'Variant', 'slug': 'variant', 'tier': 2}, {'name': 'Union Square Ventures', 'slug': 'unionsquare', 'tier': 2}, {'name': 'Standard Crypto', 'slug': 'standard-crypto', 'tier': 2}, {'name': 'Haun Ventures', 'slug': 'haun-ventures', 'tier': 3}, {'name': 'Andreessen Horowitz (a16z)', 'slug': 'andreessen-horowitz', 'tier': 1}, {'name': 'Coinbase Ventures', 'slug': 'coinbase-ventures', 'tier': 1}, {'name': 'Multicoin Capital', 'slug': 'multicoin-capital', 'tier': 1}, {'name': 'Balaji Srinivasan', 'slug': 'balaji-srinivasan', 'tier': 1}, {'name': 'Ribbit Capital', 'slug': 'ribbit-capital', 'tier': 2}, {'name': 'Standard Crypto', 'slug': 'standard-crypto', 'tier': 2}, {'name': '1confirmation', 'slug': '1-confirmation', 'tier': 2}, {'name': 'First Round Capital', 'slug': 'first-round-capital', 'tier': 2}, {'name': 'a_capital', 'slug': 'a-capital', 'tier': 3}, {'name': 'Volt Capital', 'slug': 'volt-capital', 'tier': 3}, {'name': 'Scalar Capital', 'slug': 'scalar-capital', 'tier': 3}, {'name': 'Archetype Ventures', 'slug': 'archetype-ventures', 'tier': 3}, {'name': 'Chapter One', 'slug': 'chapter-one', 'tier': 3}, {'name': 'Elad Gil', 'slug': 'elad-gil', 'tier': 3}, {'name': 'Canonical Crypto', 'slug': 'canonical-crypto', 'tier': 3}, {'name': 'Floodgate', 'slug': 'floodgate', 'tier': 4}, {'name': 'Offline Ventures', 'slug': 'offline-ventures', 'tier': 4}, {'name': 'Mischief', 'slug': 'mischief', 'tier': 4}, {'name': 'Haystack', 'slug': 'haystack', 'tier': 4}, {'name': 'Ansa Capital', 'slug': 'ansacapital', 'tier': 4}, {'name': "Todd & Rahul's Angel Fund", 'slug': 'todd-and-rahuls-angel-fund', 'tier': 5}, {'name': 'Punk6529', 'slug': 'punk6529', 'tier': None}, {'name': 'Raymond Tonsing', 'slug': 'raymond-tonsing', 'tier': None}], '$ 180.00M', 'https://twitter.com/farcaster_xyz', 'https://cryptorank.io/ico/farcaster', '133K', 'Dec 2021', ['Coinbase 29', 'a16z 18', 'Paradigm 8', 'Sfermion 4', 'Fabric Ventures 3', 'IOSG VC 3', 'Multicoin Capital 3', 'Arrington Capital 2', 'Blockchain Capital 2', 'Delphi Digital 2', 'Electric Capital 2', 'IDEO Ventures 2', 'Tribe Capital 2', 'binance 2', 'eGirl Capital 2', 'Polychain 1', 'CoinFund 5', 'Sino Global Capital 4', 'Dragonfly Capital 3', 'Huobi Ventures 3', 'Union Square Ventures 3', 'Variant 3', 'Mechanism Capital 2', 'OKX Ventures 2', 'ParaFi Capital 2', 'Social Capital 2', 'Solana Ventures 2', 'YGG Ventures 2', 'CMS Holdings 1', 'Metapurse 1', 'Not3Lau Capital 1', 'Republic Labs 1', 'Ethereum 29', 'Solana 10', 'Aptos 6', 'Cosmos 6', 'Polkadot 2', 'StarkWare 2', 'Kusama Network 1', 'LayerZero 1', 'zkSync 1', 'NFT influencer 166', 'nansen_ai 17', 'NFT 14', 'FTX 1']], ['Monad', '21 May', 'N/A', 'Strategic', 320.8889, 'Chain', [{'name': 'OKX Ventures', 'slug': 'okx-ventures', 'tier': 2}, {'name': 'Paradigm', 'slug': 'paradigm', 'tier': 1}, {'name': 'Electric Capital', 'slug': 'electric-capital', 'tier': 2}, {'name': 'Greenoaks Capital', 'slug': 'greenoaks-capital', 'tier': 2}, {'name': 'DragonFly Capital', 'slug': 'dragon-fly-capital', 'tier': 1}, {'name': 'Shima Capital', 'slug': 'shima-capital', 'tier': 2}, {'name': 'Lemniscap', 'slug': 'lemniscap', 'tier': 3}, {'name': 'Placeholder Ventures', 'slug': 'placeholder-ventures', 'tier': 3}, {'name': 'Naval Ravikant', 'slug': 'naval-ravikant', 'tier': 3}, {'name': 'Finality Capital Partners', 'slug': 'finality-capital-partners', 'tier': 5}], '$ 244.00M', 'https://twitter.com/monad_xyz', 'https://cryptorank.io/ico/monad', '281K', 'Dec 2020', ['Coinbase 10', 'Jump Capital 7', 'Electric Capital 6', 'Paradigm 6', 'eGirl Capital 6', 'IOSG VC 5', 'a16z 5', 'Delphi Digital 4', 'Multicoin Capital 3', 'Sfermion 3', 'Blockchain Capital 2', 'Fabric Ventures 1', 'Galaxy Digital 1', 'IDEO Ventures 1', 'Pantera Capital 1', 'Polychain 1', 'binance 1', 'Dragonfly Capital 10', 'CoinFund 6', 'CMS Holdings 3', 'Huobi Ventures 3', 'OKX Ventures 3', 'Variant 3', 'Hypersphere 2', 'ParaFi Capital 2', 'Social Capital 2', 'Solana Ventures 2', 'Mechanism Capital 1', 'Sino Global Capital 1', 'The Spartan Group 1', 'Solana 19', 'Ethereum 9', 'Cosmos 5', 'Polkadot 4', 'Aptos 3', 'LayerZero 2', 'Kusama Network 1', 'StarkWare 1', 'zkSync 1', 'NFT influencer 276', 'nansen_ai 22', 'NFT 7', 'FTX 3', 'Coingecko 1']]]
    # output, output_tg = await output_console(old_list)
    # print(f"project old_list: {output}")
    # print(f"project old_list tg: {output_tg}")
    print(ConsoleColors.Success + "control" + ConsoleColors.Reset)
    print(f"control_old_name: {control_old_name}")
    print(f"week_list: {week_list}")

    # with open(FILE_PATH, "r") as json_file:
    #     existing_projects = json.load(json_file)

    # existing_projects = control_old_name

    # with open(FILE_PATH, "w") as json_file:
    #     json.dump(existing_projects, json_file)

    for project in new_list:
        control_name = project[0]
        print(f"control_name: {control_name}")
        if control_name not in control_old_name:
            new_projects.append(project)
            control_old_name.add(control_name)

        # print(ConsoleColors.Warning + f"new data in json {}" + ConsoleColors.Reset)

    if new_projects:
        old_list = new_list
        result, result_tg = await output_console(new_projects)
        for project in new_projects:
            week_list.append(project)
        print(ConsoleColors.Warning + "new_projects" + ConsoleColors.Reset)
        return result, result_tg
    else:
        return None, None


async def week_control():
    """week_control."""
    result, result_tg = await output_console(week_list)
    return result, result_tg

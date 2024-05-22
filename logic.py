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
        string = string.replace(char, f"\\{char}" ).replace(",", "")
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
    output_list_tg= []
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
        output_result_tg = f"*[{escape_string(project_name)}]({project_link})*\n\n*__FUNDRAISING:__*\n  *Привлекли* {escape_string(funding_amount)}\n  *Всего собрано:* {escape_string(total_investments)}\n  *Этап:* {category}\n  *Инвестора:* _{escape_string(result_tg)}_\n\n*__TWITTER:__*\n  *Twitter Score:* {escape_string(project_twitter_rating)}\n  *Регистрация в твиттере:* {twitterscore_joined}\n  *Подписчиков \\(X\\):* {escape_string(twitterscore_followers)}\n_{escape_string_brackets(result_twitterscore_tg)}_\n \n*Дата:* {project_date}\n\\#Blockchain\\_Infrastructure \n\n* [Main Channel](https://t\\.me/jspralpha) \\| [Admin](https://t\\.me/jasper_b3ll) \\| Место для спонсора*\n"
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
    # new_projects = [['Shogun', '15 May', '$ 6.90M', 'Seed', 18.7857, 'DeFi', [{'name': 'Polychain Capital', 'slug': 'polychain-capital', 'tier': 1}, {'name': 'dao5', 'slug': 'dao5', 'tier': 4}, {'name': 'Arrington XRP Capital', 'slug': 'arrington-xrp-capital', 'tier': 2}, {'name': 'Hypersphere Ventures', 'slug': 'hypersphereventures', 'tier': 2}, {'name': 'Mirana Ventures', 'slug': 'mirana-ventures', 'tier': 2}, {'name': 'DWF Labs', 'slug': 'dwf-labs', 'tier': 2}, {'name': 'Republic', 'slug': 'republic', 'tier': 2}, {'name': 'Bryan Pellegrino', 'slug': 'bryan-pellegrino', 'tier': 2}, {'name': 'Primitive Ventures', 'slug': 'primitive-ventures', 'tier': 3}, {'name': 'Aniket Jindal', 'slug': 'aniket-jindal', 'tier': 3}, {'name': 'Maelstrom', 'slug': 'maelstrom', 'tier': 3}, {'name': 'Quinn Thompson', 'slug': 'quinn-thompson', 'tier': 3}, {'name': 'Manifold', 'slug': 'manifold', 'tier': 4}, {'name': 'CitizenX Crypto Ventures', 'slug': 'citizenx-cryptovc', 'tier': 4}, {'name': 'Flowdesk', 'slug': 'flowdesk', 'tier': 4}, {'name': 'Build A Bera Workshop', 'slug': 'build-a-bera-workshop', 'tier': 4}, {'name': 'AVentures DAO', 'slug': 'aventures-dao', 'tier': 5}, {'name': 'Meltem Demirors', 'slug': 'meltem-demirors', 'tier': None}, {'name': 'Altcoin Sherpa', 'slug': 'altcoin-sherpa', 'tier': None}, {'name': 'Cobie', 'slug': 'cobie', 'tier': None}, {'name': 'Georgios Vlachos', 'slug': 'georgios-vlachos', 'tier': None}, {'name': 'SobyLife', 'slug': 'sobylife', 'tier': None}, {'name': 'Avi Felman', 'slug': 'avi-felman', 'tier': None}, {'name': 'rushi', 'slug': 'rushi', 'tier': None}, {'name': 'JasonFromTG', 'slug': 'jasonfromtg', 'tier': None}, {'name': 'Binance Labs', 'slug': 'binance-labs', 'tier': 1}], '$ 6.90M', 'https://twitter.com/shogunfi', 'https://cryptorank.io/ico/shogun', '11.6K', 'Jan 2023', ['Delphi Digital 1', 'binance 1', 'CoinFund 1', 'Dragonfly Capital 1', 'Huobi Ventures 1', 'Hypersphere 1', 'ParaFi Capital 1', 'Sino Global Capital 1', 'Cosmos 2', 'Solana 1', 'NFT influencer 5']]]
    # output, output_tg = await output_console(old_list)
    # print(f"project old_list: {output}")
    # print(f"project old_list tg: {output_tg}")
    print(ConsoleColors.Success + "control" + ConsoleColors.Reset)
    print(f"control_old_name: {control_old_name}")
    print(f"week_list: {week_list}")

    
    with open(FILE_PATH, "r") as json_file:
        existing_projects = json.load(json_file)
    
    existing_projects = control_old_name

    with open(FILE_PATH, "w") as json_file:
        json.dump(existing_projects, json_file)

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
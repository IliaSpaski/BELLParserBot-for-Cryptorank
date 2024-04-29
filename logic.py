"""Logic for processing parsing and output to main"""

import asyncio
from parsing import parsing
from parsing import ConsoleColors



old_list = []
week_list = []


async def start_on_old_list():
    """start_on_old_list."""
    print(ConsoleColors.Warning + "start_on_old_list" + ConsoleColors.Reset)
    new_list = await parsing(10)
    global old_list
    old_list = new_list
    print(ConsoleColors.Warning + "asyncio.sleep(60)" + ConsoleColors.Reset)
    await asyncio.sleep(60) 

# def escape_string(string):
#     """start_on_old_list."""
#     chars_to_replace = "\\()_`*{}[]<>#+-.!|"
#     for char in chars_to_replace:
#         string = string.replace(char, f"\\{char}" ).replace(",", "")

#     return string

def escape_string(string):
    """start_on_old_list."""
    chars_to_replace = "\\_`*{}<>#+-.!|"
    for char in chars_to_replace:
        string = string.replace(char, f"\\{char}" ).replace(",", "")

    return string


async def output_console(result_list):
    """output_console."""
    result = ""
    output_list = []
    output_list_tg= []
    amount_count = len(result_list)
    for count in range(amount_count):
        project_name = result_list[count][0]
        project_date = result_list[count][1]
        funding_amount = result_list[count][2]
        funding_round = result_list[count][3]
        project_twitter_rating = result_list[count][4]
        category = result_list[count][5]
        investors_list = result_list[count][6]
        total_investments = result_list[count][7]
        twitter_link = result_list[count][8]
        project_link = result_list[count][9]

        # result = ""
        # for investor in investors_list:
        #     result += str(investor) + "; "


        result = ""
        for investor in investors_list:
            investor_info = f"{investor['name']}: {investor['tier']}; "
            result += investor_info

        result_tg = ""
        for investor in investors_list:
            investor_info_tg = f"[{investor['name']}](https://cryptorank.io/funds/{investor['slug']}/rounds); "
            result_tg += investor_info_tg

        output_result = f" **Название проекта:** {project_name}\n**Дата:** {project_date}\n**Сумма финансирования:** {funding_amount}\n**Тип финансирования:** {funding_round}\n**Оценка Twitter:** {project_twitter_rating}\n**Категория проекта:** {category}\n**Всего инвестиций проекта:** {total_investments}\n**Twitter:** <{twitter_link}> \n**Ссылка проекта:** <{project_link}>\n**Инвестора:**\n{result}\n------------------------------------------------\n"
        output_list.append(output_result)
        # output_result_tg = f"Название проекта: {project_name}\nДата {project_date}\nСумма финансирования: {funding_amount}\nТип финансирования:  {funding_round}\n Оценка Twitter:  {project_twitter_rating}\n Категория проекта:  {category}\n Всего инвестиций проекта:  {total_investments}\n Twitter:  <{twitter_link}> \n Ссылка проекта:  <{project_link}>\n Инвестора: {result}\n------------------------------------------------\n"
        output_result_tg = f"*Эмодзи проекта* [{project_name}]({project_link}):\n\nИнвестиция: {funding_amount}\nЭтап: {category}\nИнвестора: {escape_string(result_tg)}\n\nДата {project_date}\n\n\\#Blockchain\\_Infrastructure \nСсылки на мои паблики\n"
        output_list_tg.append(output_result_tg)
    return output_list, output_list_tg  



async def control(amount_project):
    """control."""
    amount = amount_project
    new_list = await parsing(amount)
    # print(f"project new_list: {new_list}")
    global old_list
    new_projects = []
    # new_projects = [['Iskra', '23 Apr', 'N/A', 'Strategic', 'N/A', 'GameFi', [{'name': 'Animoca Brands', 'slug': 'animoca-brands', 'tier': 2}, {'name': 'Krust', 'slug': 'krustuniverse', 'tier': 4}, {'name': 'Wemade  ', 'slug': 'wemade', 'tier': 3}, {'name': 'Kakao Investment', 'slug': 'kakaoinvestment', 'tier': 4}, {'name': 'Neowiz', 'slug': 'neowiz', 'tier': 5}], '$ 34.15M', 'https://twitter.com/iskra_world', 'https://cryptorank.io/ico/iskra'], ['Prime Intellect', '23 Apr', '$ 5,500,000', 'Seed', 'N/A', 'Blockchain Service', [{'name': 'CoinFund', 'slug': 'coin-fund', 'tier': 2}, {'name': 'Distributed Global', 'slug': 'distributedglobal', 'tier': 2}, {'name': 'Collab+Currency', 'slug': 'collab-currency', 'tier': 3}, {'name': 'Protocol Labs', 'slug': 'protocol-labs', 'tier': 3}, {'name': 'Compound Labs', 'slug': 'compound-labs', 'tier': 3}, {'name': 'Scott Moore', 'slug': 'scott-moore', 'tier': 4}, {'name': 'Andrew Kang', 'slug': 'andrew-kang', 'tier': None}, {'name': 'Joe Lallouz', 'slug': 'joe-lallouz', 'tier': None}, {'name': 'Erik Voorhees', 'slug': 'erik-voorhees', 'tier': None}, {'name': 'dcbuilder.eth', 'slug': 'dcbuilder-eth', 'tier': None}, {'name': 'Riva Tez', 'slug': 'riva-tez', 'tier': None}, {'name': 'Benjamin Fielding', 'slug': 'fenbielding', 'tier': None}], '$ 5.50M', '', 'https://cryptorank.io/ico/prime-intellect']]
    control_old_name = {project[0] for project in old_list}
    # output = await output_console(old_list)
    # print(f"project: {output}")
    print(ConsoleColors.Success + "control" + ConsoleColors.Reset)
    print(f"control_old_name: {control_old_name}")
    for project in new_list:
        control_name = project[0]
        print(f"control_name: {control_name}")
        if control_name not in control_old_name:
            new_projects.append(project)
            control_old_name.add(control_name)
    if new_projects:
        old_list = new_list
        result, result_tg = await output_console(new_projects)
        week_list.append(new_projects)
        print(ConsoleColors.Warning + "new_projects" + ConsoleColors.Reset)
        return result, result_tg
    else:
        return None, None

async def week_control():
    """week_control."""
    result, result_tg = await output_console(week_list)
    return result, result_tg
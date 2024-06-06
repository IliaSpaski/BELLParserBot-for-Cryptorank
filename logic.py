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


def string_brackets(string):
    """start_on_old_list."""
    chars_to_replace = "_/"
    for char in chars_to_replace:
        string = string.replace(" ", "_").replace("/", "_").replace("-", "_")
        string = string.replace(char, f"\\{char}")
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
        twitter = result_list[count][8]
        twitter_link = str(twitter)
        website = result_list[count][9]
        link_website = str(website)
        project_link = result_list[count][10]
        twitterscore_followers = result_list[count][11]
        twitterscore_joined = result_list[count][12]
        twitterscore_arr_tags = result_list[count][13]

        if funding_amount == "N/A":
            total_investments = funding_amount

        full_links = ""
        if link_website != "N/A":
            full_links = f"\n[web]({link_website}) \\| [twitter]({twitter_link})"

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
        output_result_tg = f"*[{escape_string(project_name)}]({project_link})*\n\n*__FUNDRAISING:__*\n  *Привлекли* {escape_string(funding_amount)}\n  *Всего собрано:* {escape_string(total_investments)}\n  *Этап:* {escape_string(funding_round)}\n  *Инвестора:* _{escape_string(result_tg)}_\n\n*__TWITTER:__*\n  *Twitter Score:* {escape_string(project_twitter_rating)}\n  *Регистрация в твиттере:* {twitterscore_joined}\n  *Подписчиков \\(X\\):* {escape_string(twitterscore_followers)}\n_{escape_string_brackets(result_twitterscore_tg)}_\n{full_links}\n*Дата:* {project_date}\n\\#{string_brackets(category)} \n"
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

    # new_projects = []
    # output, output_tg = await output_console(old_list)
    # print(f"project old_list: {output}")
    # print(f"project old_list tg: {output_tg}")
    print(ConsoleColors.Success + "control" + ConsoleColors.Reset)
    print(f"control_old_name: {control_old_name}")
    print(f"week_list: {week_list}")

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

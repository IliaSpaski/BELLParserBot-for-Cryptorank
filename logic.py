"""Logic for processing parsing and output to main"""

import asyncio
from parsing import parsing
from parsing import ConsoleColors



old_list = []


async def start_on_old_list():
    """start_on_old_list."""
    print(ConsoleColors.Warning + "start_on_old_list" + ConsoleColors.Reset)
    new_list = await parsing(10)
    global old_list
    old_list = new_list
    print(ConsoleColors.Warning + "asyncio.sleep(60)" + ConsoleColors.Reset)
    await asyncio.sleep(60)


async def output_console(result_list):
    """output_console."""
    result = ""
    output_list = []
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

        result = ""
        for investor in investors_list:
            result += str(investor) + "; "

        output_result = f"**Название проекта:** {project_name}\n**Дата:** {project_date}\n**Сумма финансирования:** {funding_amount}\n**Тип финансирования:** {funding_round}\n**Оценка Twitter:** {project_twitter_rating}\n**Категория проекта:** {category}\n**Всего инвестиций проекта:** {total_investments}\n**Twitter:** <{twitter_link}> \n**Ссылка проекта:** <{project_link}>\n**Инвестора:**\n{result}\n------------------------------------------------\n"
        output_list.append(output_result)

    return output_list


async def control(amount_project):
    """control."""
    amount = amount_project
    new_list = await parsing(amount)
    global old_list
    new_projects = []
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
        result = await output_console(new_projects)
        print(ConsoleColors.Warning + "new_projects" + ConsoleColors.Reset)
        return result
    else:
        return None

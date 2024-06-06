"""Page parsing file"""

import datetime
from io import BytesIO
import asyncio
import aiohttp
from PIL import Image
import requests
import json
from bs4 import BeautifulSoup


CLASS_NAME_PATH = "block_class_name.json"

with open(CLASS_NAME_PATH, "r", encoding="utf-8") as file:
    data = json.load(file)


class ConsoleColors:
    """ConsoleColors"""

    Success = "\033[92m"
    Warning = "\033[93m"
    Error = "\033[91m"
    Reset = "\033[0m"


async def parsing_investors(session, project_link):
    """parsing_investors."""
    link = project_link.lower().replace("/ico/", "")
    url = (
        f"https://api.cryptorank.io/v0/funding-rounds/with-investors/by-coin-key/{link}"
    )
    try:
        async with session.get(url) as response:
            if response.status == 200:
                investors_list = []
                data = await response.json()
                for funding_round in data:
                    for investor in funding_round["investors"]:
                        investor_data = {
                            "name": investor["name"],
                            "slug": investor["slug"],
                            "tier": investor["tier"],
                        }
                        investors_list.append(investor_data)
                return investors_list
            else:
                print(
                    ConsoleColors.Error
                    + f"Failed to parse data. Status code: {response.status}"
                    + ConsoleColors.Reset
                )
    except aiohttp.ClientError as e:
        print(
            ConsoleColors.Error
            + f"Failed to fetch data from Cryptorank API: {url}, {e}, {datetime.datetime.now().time()}"
            + ConsoleColors.Reset
        )
        return None


async def parsing_twitterscore(session, twitter_link):
    """parsing_twitterscore."""
    if twitter_link.endswith("/"):
        twitter_link = twitter_link[:-1]
    link = twitter_link.replace("https://twitter.com/", "")
    url = f"https://twitterscore.io/twitter/{link}/overview/"
    result_parsing_twitterscore = []
    twitter_rating = "N/A"
    url_twitter_rating = (
        f"https://twitterscore.io/twitter/graph/ajax/?accountSlug={link}"
    )

    try:
        async with session.get(url) as response:
            if response.status == 200:
                async with session.get(url_twitter_rating) as response1:
                    if response1.status == 200:
                        data = await response1.json()
                        if data["scores"]:
                            last_score = data["scores"][-1]
                            twitter_rating = last_score["value"]
                        else:
                            twitter_rating = "N/A"

                        result_parsing_twitterscore.append(twitter_rating)
                    else:
                        print(
                            ConsoleColors.Error
                            + f"Failed to parse twitter. Status code: {response.status}"
                            + ConsoleColors.Reset
                        )

                html = await response.text()
                soup = BeautifulSoup(html, "html.parser")

                followers = soup.find_all("span", class_="more-info-data")[0].get_text(
                    strip=True
                )
                joined = soup.find_all("span", class_="more-info-data")[1].get_text(
                    strip=True
                )
                result_parsing_twitterscore.append(followers)
                result_parsing_twitterscore.append(joined)

                url_top_followers = (
                    f"https://twitterscore.io/twitter/{link}/topFollowers/"
                )

                async with session.get(url_top_followers) as response:
                    if response.status == 200:
                        html = await response.text()
                        soup = BeautifulSoup(html, "html.parser")

                        top_followers_div = soup.find(
                            "div", class_="content-wrapper d-flex-c"
                        )

                        if top_followers_div != None:

                            tags_blocks = top_followers_div.find_all(
                                "div", class_="tags-block"
                            )

                            result_parsing_top_followers = []

                            for block in tags_blocks:
                                buttons = block.find_all(
                                    "button", class_="overview-tags-list-item"
                                )
                                for button in buttons:
                                    text = " ".join(
                                        span.get_text()
                                        for span in button.find_all("span")
                                    )
                                    result_parsing_top_followers.append(text)

                            result_parsing_twitterscore.append(
                                result_parsing_top_followers
                            )
                        else:
                            print(
                                ConsoleColors.Error
                                + "Top_followers_div None."
                                + ConsoleColors.Reset
                            )
                    else:
                        print(
                            ConsoleColors.Error
                            + f"Failed to parse topFollowers. Status code: {response.status}"
                            + ConsoleColors.Reset
                        )

                return result_parsing_twitterscore
            else:
                print(
                    ConsoleColors.Error
                    + f"Failed to parse twitterscore. Status code: {response.status}"
                    + ConsoleColors.Reset
                )
                return None
    except aiohttp.ClientError as e:
        print(
            ConsoleColors.Error
            + f"Failed to fetch data from Cryptorank API: {url}, {e}, {datetime.datetime.now().time()}"
            + ConsoleColors.Reset
        )
        return None


async def parsing(amount_project):
    """parsing."""
    amount = amount_project
    count = 0
    result_list = []
    async with aiohttp.ClientSession() as session:
        async with session.get("https://cryptorank.io/funding-rounds") as response:
            if response.status == 200:
                html = await response.text()
                soup = BeautifulSoup(html, "html.parser")
                print(
                    ConsoleColors.Success
                    + f"parsing on {datetime.datetime.now().time()}"
                    + ConsoleColors.Reset
                )
                
                for cell in soup.find_all("tr", class_=data["investor_block"]):
                    # print(f"cell {count}")
                    project_name = cell.find(
                        "span", class_=data["project_name_block"]
                    ).get_text(strip=True)
                    # print("12")
                    project_link = cell.find("a", class_=data["project_link_block"])[
                        "href"
                    ].replace("#funding-rounds", "")
                    # print("13")
                    full_project_link = f"https://cryptorank.io{project_link}"
                    # print("14")
                    project_date = cell.find(
                        "td", class_=data["project_date_block"]
                    ).get_text(strip=True)
                    # print("15")
                    funding_amount = cell.find(
                        "td", class_=data["funding_amount_block"]
                    ).get_text(strip=True)
                    # print("16")
                    funding_round = cell.find(
                        "td", class_=data["funding_round_block"]
                    ).get_text(strip=True)
                    # print("17")
                    twitter_rating = cell.find(
                        "div", class_=data["twitter_rating_block"]
                    )
                    # print("18")
                    project_twitter_rating = (
                        twitter_rating.text if twitter_rating else "N/A"
                    )

                    investors_list = await parsing_investors(session, project_link)
                    # print("20")
                    url = f"https://cryptorank.io{project_link}"
                    async with session.get(url) as response:
                        # print(project_link)
                        # print("21")
                        if response.status == 200:
                            html = await response.text()
                            soup = BeautifulSoup(html, "html.parser")
                            try:
                                total_investments = soup.find_all(
                                    "p", class_=data["total_investments_block"]
                                )[1].get_text(strip=True)
                                # print("22")

                                category = soup.find(
                                    "p", class_=data["category_block"]
                                ).get_text(strip=True)
                                # print("23")

                                custom_filename = (
                                    f'{project_link.replace("/ico/","")}.png'
                                )
                                custom_path = "./img/"
                                file_path = custom_path + custom_filename

                                # print("file_path")
                                # print(file_path)
                                img_tag = soup.find("img", class_=data["img_tag_block"])
                                # print("img_tag")
                                # print(img_tag)

                                if img_tag:
                                    img_src = img_tag.get("src")

                                    # print("img_src")
                                    # print(img_src)

                                    response = requests.get(img_src)
                                    img = Image.open(BytesIO(response.content))

                                    img.thumbnail((100, 100))

                                    with open(file_path, "wb") as f:
                                        img.save(f, "PNG")

                                    print(
                                        f"Изображение успешно сохранено как {custom_filename}"
                                    )

                                else:
                                    print(
                                        ConsoleColors.Error
                                        + f"Изображение не найдено на странице."
                                        + ConsoleColors.Reset
                                    )

                            except:
                                total_investments = "N/A"
                                category = "N/A"
                        else:
                            print(
                                ConsoleColors.Error
                                + f"Failed to parse data investments. Status code: {response.status}"
                                + ConsoleColors.Reset
                            )

                    twitter_url = url.replace("ico", "price")
                    twitterscore_list = []

                    twitterscore_followers = "N/A"
                    twitterscore_joined = "N/A"
                    twitterscore_arr_tags = []
                    async with session.get(twitter_url) as response:
                        if response.status == 200:
                            twitter_link = ""
                            link_website = "N/A"
                            html = await response.text()
                            soup = BeautifulSoup(html, "html.parser")

                            
                            link_website = soup.find_all(
                                "a", class_="sc-f910907-0 eQRIpA"
                            )[0]["href"]                       

                            links = soup.find_all("a", class_="sc-f910907-0 eQRIpA")
                            for link in links:
                                if link["href"].startswith("https://twitter.com"):
                                    twitter_link = link["href"]
                                    twitterscore_list = await parsing_twitterscore(
                                        session, twitter_link
                                    )

                                    if twitterscore_list is not None:
                                        # print("twitterscore_list")
                                        # print(twitter_link)
                                        # print(twitterscore_list)
                                        project_twitter_rating = twitterscore_list[0]
                                        twitterscore_followers = twitterscore_list[1]
                                        twitterscore_joined = twitterscore_list[2]
                                        twitterscore_arr_tags = twitterscore_list[3]
                                    break
                                else:
                                    twitter_link = "N/A"
                        else:
                            print(
                                ConsoleColors.Error
                                + f"Failed to parse data twitter. Status code: {response.status}"
                                + ConsoleColors.Reset
                            )

                    output_list = [
                        project_name,
                        project_date,
                        funding_amount,
                        funding_round,
                        project_twitter_rating,
                        category,
                        investors_list,
                        total_investments,
                        twitter_link,
                        link_website,
                        full_project_link,
                        twitterscore_followers,
                        twitterscore_joined,
                        twitterscore_arr_tags,
                    ]
                    result_list.append(output_list)

                    count += 1
                    await asyncio.sleep(10)
                    # await asyncio.sleep(1)

                    if count == amount:
                        break

                print(
                    ConsoleColors.Success
                    + f"parsing off {datetime.datetime.now().time()}"
                    + ConsoleColors.Reset
                )

                return result_list
            else:
                print(
                    ConsoleColors.Error
                    + f"Failed to fetch data from https://cryptorank.io/funding-rounds. Status code: {response.status} {datetime.datetime.now().time()}"
                    + ConsoleColors.Reset
                )

"""Page parsing file"""

import datetime
from io import BytesIO
import asyncio
import aiohttp
from PIL import Image
import requests
import json
from bs4 import BeautifulSoup


class ConsoleColors:
    """ConsoleColors"""

    Success = "\033[92m"
    Warning = "\033[93m"
    Error = "\033[91m"
    Reset = "\033[0m"


async def parsing_investors(session, project_link):
    """parsing_investors."""
    link = project_link.lower().replace("/ico/", "")
    url = f"https://api.cryptorank.io/v0/funding-rounds/with-investors/by-coin-key/{link}"
    try:
        async with session.get(url) as response:
            if response.status == 200:
                investors_list = []
                data = await response.json()
                for funding_round in data:
                    for investor in funding_round['investors']:
                        investor_data = {
                            "name": investor["name"],
                            "slug": investor["slug"],
                            "tier": investor["tier"]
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
    if twitter_link.endswith('/'):
        twitter_link = twitter_link[:-1]
    link = twitter_link.replace("https://twitter.com/", "")
    url = f"https://twitterscore.io/twitter/{link}/overview/"
    result_parsing_twitterscore = []
    twitter_rating = "N/A"
    url_twitter_rating = f"https://twitterscore.io/twitter/graph/ajax/?accountSlug={link}"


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
                        print(ConsoleColors.Error
                        + f"Failed to parse . Status code: {response.status}"
                        + ConsoleColors.Reset)
            
                html = await response.text()
                soup = BeautifulSoup(html, "html.parser")
                
                # twitter_rating = soup.find("span", class_="followersCountInside")
                # print(f"twitter_rating: {twitter_rating}")

                return result_parsing_twitterscore
            else:
                print(ConsoleColors.Error
                        + f"Failed to parse . Status code: {response.status}"
                        + ConsoleColors.Reset)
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
                for cell in soup.find_all(
                    "tr", class_="sc-7ff8d1ea-0 kuuWTw init-scroll"
                ):
                    # print(f"cell {count}")
                    project_name = cell.find(
                        "span", class_="sc-ce25b3f-0 iTMjXc"
                    ).get_text(strip=True)
                    # print("12")
                    project_link = cell.find("a", class_="sc-ce25b3f-6 cZJxcR")[
                        "href"
                    ].replace("#funding-rounds", "")
                    # print("13")
                    full_project_link = f"https://cryptorank.io{project_link}"
                    # print("14")
                    project_date = cell.find(
                        "td", class_="sc-67ec7576-0 dEZesu sc-688d708a-0 ukvgy"
                    ).get_text(strip=True)
                    # print("15")
                    funding_amount = cell.find(
                        "td", class_="sc-67ec7576-0 cqMRXb sc-ebc32dcf-0 bZbfEj"
                    ).get_text(strip=True)
                    # print("16")
                    funding_round = cell.find(
                        "td", class_="sc-67ec7576-0 dEZesu"
                    ).get_text(strip=True)
                    # print("17")   
                    twitter_rating = cell.find("span", class_="sc-50f3633f-0 cgOUlV")
                    # print("18")
                    project_twitter_rating = (
                        twitter_rating.text if twitter_rating else "N/A"
                    )
                    # print("19")
                    category = cell.find("td", class_="sc-67ec7576-0 kFpRjP").get_text(
                        strip=True
                    )
                    investors_list = await parsing_investors(session, project_link)
                    # print("20")
                    url = f"https://cryptorank.io{project_link}"
                    async with session.get(url) as response:
                        if response.status == 200:
                            html = await response.text()
                            soup = BeautifulSoup(html, "html.parser")
                            try:
                                total_investments = soup.find_all(
                                    "p", class_="sc-50f3633f-0 bPrYvn"
                                )[1].get_text(strip=True)

                                custom_filename = f'{project_link.replace("/ico/","")}.png'
                                custom_path = "./img/"
                                file_path = custom_path + custom_filename
                                img_tag = soup.find("img", class_="sc-877f9df3-6")

                                if img_tag:
                                    img_src = img_tag.get("src")

                                    response = requests.get(img_src)
                                    img = Image.open(BytesIO(response.content))

                                    img.thumbnail((100, 100))

                                    with open(file_path, "wb") as f:
                                        img.save(f, "PNG")
                                    print(f"Изображение успешно сохранено как {custom_filename}")

                                else:
                                    print(ConsoleColors.Error
                                + f"Изображение не найдено на странице."
                                + ConsoleColors.Reset)

                            except:
                                total_investments = "N/A"
                        else:
                            print(
                                ConsoleColors.Error
                                + f"Failed to parse data investments. Status code: {response.status}"
                                + ConsoleColors.Reset
                            )

                    twitter_url = url.replace("ico", "price")
                    twitterscore_list = []
                    async with session.get(twitter_url) as response:
                        if response.status == 200:
                            twitter_link = ""
                            html = await response.text()
                            soup = BeautifulSoup(html, "html.parser")
                            links = soup.find_all("a", class_="sc-f910907-0 eQRIpA")
                            for link in links:
                                if link["href"].startswith("https://twitter.com"):
                                    twitter_link = link["href"]
                                    twitterscore_list = await parsing_twitterscore(session, twitter_link)
                                    
                                    if twitterscore_list is not None:
                                        project_twitter_rating = twitterscore_list[0]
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
                        full_project_link,
                    ]
                    result_list.append(output_list)

                    count += 1
                    await asyncio.sleep(6)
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



"""Page parsing file"""

import datetime
import asyncio
import aiohttp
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
    url = f"https://api.cryptorank.io/v0/coins/{link}/investors-list?limit=10&skip=0"
    try:
        async with session.get(url) as response:
            if response.status == 200:
                data = await response.json()
                investors = data["investors"]
                investors_list = [
                    f"{investor['name']}, ({investor['tier']})"
                    for investor in investors
                ]
                return investors_list
            else:
                print(f"Failed to parse data. Status code: {response.status}")
    except aiohttp.ClientError as e:
        print(
            ConsoleColors.Error
            + f"Failed to fetch data from Cryptorank API: {url}, {e}, {datetime.datetime.now().time()}"
            + ConsoleColors.Reset
        )
        return None
    


async def parsing_info(session, project_link):
    """parsing_investors."""
    info = []
    link = project_link
    url = f"https://crypto-fundraising.info{link}"
    try:
        async with session.get(url) as response:
            if response.status == 200:
                html = await response.text()
                soup = BeautifulSoup(html,"html.parser")
  
                
                project_date = soup.find_all("div", class_="raisedin")
                
                
                
                funding_amount = soup.find("div", class_="raisedinvalue").get_text(strip=True)

                funding_round = soup.find("div", class_="roundtype")
                funding_round = (
                    funding_round.text if funding_round else "N/A"
                )

                project_twitter_rating = "N/A"

                category = soup.find("div", class_="cats-wrap").get_text(strip=True)

                investors_list = []

                investors = soup.find_all('a', class_='investlogo-newrised')   
                print(f"investors: {investors}")          
                for count in investors:
                    title_text = count.get('title')
                    investors_list.append(title_text)

                investments = soup.find("h2", class_="sprojh2 iftotis")
                total_investments = investments.find_all("span", class_="abbrusd numeric")
                
                # twitter_link = "N/A"

                links = soup.find("div", class_="links-wrap")
                print(f"links: {links}")
                twitter_link = links.find_all('a', class_='investlogo-newrised')
                for count in twitter_link:
                    if count["href"].startswith("https://twitter.com"):
                        twitter_link = count["href"]
                        break
                    else:
                        twitter_link = "N/A"

                full_project_link = f"https://crypto-fundraising.info/{project_link}"

                
                info = [project_date, funding_amount, funding_round, project_twitter_rating, category, investors_list, total_investments, twitter_link, full_project_link]

               
                return info
            else:
                print(f"Failed to parse data. Status code: {response.status}")
    except aiohttp.ClientError as e:
        print(
            ConsoleColors.Error
            + f"Failed to fetch data from Cryptorank API: {url}, {e}, {datetime.datetime.now().time()}"
            + ConsoleColors.Reset
        )
        return None


    
async def parsing_cryptofundraising(amount_project):
    amount = amount_project
    count = 0
    result_list = []
    async with aiohttp.ClientSession() as session:
        async with session.get("https://crypto-fundraising.info/deal-flow/?") as response:
            if response.status == 200:
                html = await response.text()
                soup = BeautifulSoup(html,"html.parser")
                print(
                    ConsoleColors.Success
                    + f"parsing cryptofundraising on {datetime.datetime.now().time()}"
                    + ConsoleColors.Reset
                )
                for cell in soup.find_all(
                    "div", class_="hp-table-row hpt-data"
                ):
                    # print(f"cell {count})
                    project_name = cell.find(
                        "h5", class_="cointitle"
                    ).get_text(strip=True)
                    project_link = cell.find("a", class_="t-project-link")["href"]

                    info = await parsing_info(session, project_link)

                    project_date = info[0]
                    funding_amount = info[1]
                    funding_round = info[2]
                    project_twitter_rating = info[3]
                    category = info[4]
                    investors_list = info[5]
                    total_investments = info[6]
                    twitter_link = info[7]
                    full_project_link = info[8]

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
                        full_project_link
                    ]
                    result_list.append(output_list)

                    count += 1
                    await asyncio.sleep(1)
                    if count == amount:
                        break

                print(
                    ConsoleColors.Success
                    + f"parsing cryptofundraising off {datetime.datetime.now().time()}"
                    + ConsoleColors.Reset
                )
                print(result_list)
                return result_list
            else:
                print(
                    ConsoleColors.Error
                    + f"Failed to fetch data from https://cryptorank.io/funding-rounds. Status code: {response.status} {datetime.datetime.now().time()}"
                    + ConsoleColors.Reset
                )
                


async def parsing_cryptorank(amount_project):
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
                    category = cell.find("p", class_="sc-50f3633f-0 CfiCT").get_text(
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
                            except:
                                total_investments = "N/A"
                        else:
                            print(
                                ConsoleColors.Error
                                + f"Failed to parse data investments. Status code: {response.status}"
                                + ConsoleColors.Reset
                            )
                    twitter_url = url.replace("ico", "price")
                    async with session.get(twitter_url) as response:
                        if response.status == 200:
                            twitter_link = ""
                            html = await response.text()
                            soup = BeautifulSoup(html, "html.parser")
                            links = soup.find_all("a", class_="sc-f910907-0 eQRIpA")
                            for link in links:
                                if link["href"].startswith("https://twitter.com"):
                                    twitter_link = link["href"]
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
                    await asyncio.sleep(1)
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

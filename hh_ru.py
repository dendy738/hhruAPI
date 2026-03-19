import aiohttp
import asyncio
from config import URL, FILE_NAME
import json
from pathlib import Path


async def fetch_data(url):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            try:
                if response.status == 200:
                    return await response.json()
                else:
                    return {}
            except aiohttp.ClientConnectionError:
                return {}
            except aiohttp.ServerTimeoutError:
                return {}


def create_file():
    file = Path(__file__).resolve().parent.joinpath(FILE_NAME)
    if not file.exists():
        file.touch()


async def write_to_file(data):
    with open(FILE_NAME, 'a') as file:
        file.write('\n')
        json.dump(data, file)
    return


async def vacancy(vacancy_list):
    tasks = []
    for v in vacancy_list:
        tasks.append(write_to_file(v))

    await asyncio.gather(*tasks)


async def main():
    create_file()
    job = input('Enter your desire job: ')
    url = URL + f'?text={job.strip()}'
    pages = []
    for p in range(200):
        pages.append(fetch_data(url + f'&page={p}&per_page=100'))

    vacancies = await asyncio.gather(*pages)
    cors = []
    for vac in vacancies:
        if not vac:
            continue
        cors.append(vacancy(vac.get('items', [])))

    await asyncio.gather(*cors)


if __name__ == '__main__':
    asyncio.run(main())

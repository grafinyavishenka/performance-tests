import asyncio
import httpx


async def fetch_url(url: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(url)

        return response.status_code, response.text[:50]


async def main():
    urls = [
        "https://postman-echo.com/delay/1",
        "https://postman-echo.com/delay/2"
    ]

    results = await asyncio.gather(*(fetch_url(url) for url in urls))

    for status, text in results:
        print(f"Статус ответа: {status}, начало текста: {text}")


if __name__ == "__main__":
    asyncio.run(main())

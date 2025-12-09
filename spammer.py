import asyncio
import aiohttp
import sys

# Usage: python spammer.py <ZUPLO_URL> <BOB_KEY>
async def fetch(i, session, url, key):
    try:
        # ssl=False logic is handled in session connector
        async with session.get(url, headers={"Authorization": f"Bearer {key}"}) as response:
            if response.status == 200:
                print(f"Request {i}:  Success (200 OK)")
            elif response.status == 429:
                print(f"Request {i}:  RATE LIMITED (429 Too Many Requests)")
            else:
                print(f"Request {i}:  Error {response.status}")
    except Exception as e:
        print(f"Request {i}:  Failed {e}")

async def main():
    if len(sys.argv) < 3:
        sys.exit("Usage: python spammer.py <ZUPLO_URL> <BOB_KEY>")

    url, key = sys.argv[1], sys.argv[2]
    print(f" Starting parallel spam attack on {url}...")

    # mimic ssl._create_unverified_context()
    connector = aiohttp.TCPConnector(ssl=False)
    async with aiohttp.ClientSession(connector=connector) as session:
        await fetch(0, session, url, key)
        await fetch(1, session, url, key)
        await fetch(2, session, url, key)
        tasks = [fetch(i, session, url, key) for i in range(3, 600)]
        await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(main())

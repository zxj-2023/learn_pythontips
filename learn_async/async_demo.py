from time import sleep, perf_counter
import asyncio

#定义协程函数
async def fetch_url(url):
    print(f'Fetching the url')
    #把阻塞操作包装成协程
    await asyncio.sleep(1)
    print('Finished fetching')
    return 'url_content'

async def read_file(filepath):
    print('Reading the file')
    await asyncio.sleep(1)
    print('Finished reading')
    return 'file_content'

#若想使用await，需要把main函数定义成协程函数
async def main():
    url = 'example.com'
    filepath = 'example.txt'
    #创建任务
    # tasks = [asyncio.create_task(coro) for coro in [
    #     fetch_url(url),
    #     read_file(filepath)]]
    # fetch_result = await tasks[0]
    # read_result = await tasks[1]
    
    # results = await asyncio.gather(
    #     fetch_url(url),
    #     read_file(filepath))
    # print(results)
    
    results = asyncio.as_completed([
        fetch_url(url),
        read_file(filepath)])
    for result in results:
        print(await result)

if __name__ == '__main__':
    start_time = perf_counter()
    #创建事件循环
    asyncio.run(main())
    end_time = perf_counter()
    print(f'Time taken: {end_time - start_time:.2f} seconds')
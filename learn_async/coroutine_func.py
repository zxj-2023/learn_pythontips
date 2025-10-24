import asyncio

#协程函数
async def coroutine_func():
    return 'coroutine_result'

def main():
    print(coroutine_func())
    result = asyncio.run(coroutine_func())
    print("---")
    print(result)
    

if __name__ == '__main__':
    main()
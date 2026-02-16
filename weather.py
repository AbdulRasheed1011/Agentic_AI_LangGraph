from mcp.server.fastmcp import FastMCP

mcp = FastMCP()

@mcp.tool()
async def get_weather(location: str)-> str:
    '''Get the location's weather'''
    return "The New York weather is rainy"

if __name__ == '__main__':
    mcp.run(transport = 'streamable-http')


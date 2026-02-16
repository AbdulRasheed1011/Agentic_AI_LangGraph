from mcp.server.fastmcp import FastMCP
 
mcp = FastMCP('Math')

@mcp.tool()
def add(a:int, b: int)-> int:
    ''''Summary
    Adding to two numbers
    '''
    return a+b

@mcp.tool()
def multiply(a:int, b:int) -> int:
    '''Summary 
    Multiply two numbers'''
    return a*b 

# The transport = 'stdio' argument tells the server to"
# use standard Input/output (stdin and stdout) to recieve and response to tool function calls

if __name__ == 'main': 
    mcp.run(transport = 'stdio')
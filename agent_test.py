
from agent import agent
from print_readable import print_readable

# Run agent with test input
response = agent.invoke({"messages": [{"role": "user", "content": "What is the weather in New York?"}]})
# print ("Response 1:\n", response["messages"][-1].content)
print_readable(response)

response2 = agent.invoke({"messages": [{"role": "user", "content": "what is 5 plus 7?"}]})

# print ("Response 2:\n", response2["messages"][-1].content)
print_readable(response2)
# print(response2)


response3 = agent.invoke({"messages": [{"role": "user", "content": "What will the temperature be tomorrow in Dublin, and what is 2 + 2"}]})
print_readable(response3)
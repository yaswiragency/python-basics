class Tool:
    def __init__(self, name, cost):
        self.name=name
        self.cost=cost
weather_tool = Tool("weather", 0)
news_tool = Tool("news", 5)
print(weather_tool.name)
print(weather_tool.cost)
print(news_tool.name)
print(news_tool.cost)

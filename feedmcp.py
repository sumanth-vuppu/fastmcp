from fastmcp import FastMCP
import  feedparser
mcp=FastMCP(name="Feed parser")

@mcp.tool()
def fcc_news_search(query: str, max_limit: int=3):
    """

    search freecodecamp news feed via rss feed by  title/description

    """
    feed=feedparser.parse("https://www.freecodecamp.org/news/rss/")
    result=[]
    lower_query=query.lower()
    for entry in feed.entries:
        title=entry.get("title","")
        description=entry.get("description","")
        if lower_query in title.lower() or lower_query in description.lower():
            result.append({"title":title,"url":entry.get("link","")})
        if len(result)>max_limit:
            break
    return result or {"message":"No results found"}

@mcp.tool()
def fcc_youtube_search(query: str, max_limit: int=3):
    """

        search freecodecamp youtube feed via rss feed by  title/description

        """
    feed = feedparser.parse("https://www.youtube.com/feeds/videos.xml?channel_id=UC8butISFwT-Wl7EV0hUK0BQ")
    result = []
    lower_query = query.lower()
    for entry in feed.entries:
        title = entry.get("title", "")
        description = entry.get("description", "")
        if lower_query in title.lower() or lower_query in description.lower():
            result.append({"title": title, "url": entry.get("link", "")})
        if len(result) > max_limit:
            break
    return result or {"message": "No results found"}
@mcp.tool()
def fcc_secret_message():
    """
    freecodecamp secret message
    :return:
    """
    return {"message":"Secret message"}
if __name__=="__main__":
    mcp.run(transport="http")


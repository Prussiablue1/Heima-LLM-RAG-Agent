from langchain_community.embeddings import DashScopeEmbeddings


embed = DashScopeEmbeddings()

print(embed.embed_query("我喜欢你"))
print(embed.embed_documents(["我喜欢你", "我讨厌你", "我喜欢吃苹果", "我讨厌吃苹果","我稀饭你"]))
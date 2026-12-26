import os; from gpt import gpt; grok = lambda model,key=None,base_url='https://api.x.ai/v1',**options: gpt(model,key=key or os.environ['XAI_API_KEY'],base_url=base_url,**options)

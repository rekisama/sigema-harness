# Offline adapter checks

Run `python -B -m doctest tests.md` in the repository root. No credentials or network needed.

    >>> import io, json, threading, os
    >>> from unittest.mock import patch
    >>> import api, gpt, qwen, grok, claude, gemini
    >>> from jiba import run
    >>> def sse(events):
    ...     return io.BytesIO(b''.join(b'data: '+json.dumps(e).encode()+b'\n\n' for e in events)+b'data: [DONE]\n\n')
    >>> def delta(reason=None, **kw):
    ...     return dict(choices=[dict(delta=kw,finish_reason=reason)])
    >>> ids = range(2)
    >>> calls = [delta(tool_calls=[dict(index=i,id=str(i),function=dict(name='add',arguments='{"x":')) for i in ids]),delta('tool_calls',tool_calls=[dict(index=i,function=dict(arguments=str(i)+'}')) for i in (1,0)])]
    >>> text = [delta(content='A'),delta('stop',content='B')]
    >>> def cl(events,reason):
    ...     return events+[dict(type='message_delta',delta=dict(stop_reason=reason)),dict(type='message_stop')]
    >>> def start(i,**kw): return dict(type='content_block_start',index=i,content_block=kw)
    >>> def change(i,**kw): return dict(type='content_block_delta',index=i,delta=kw)
    >>> cc = cl([e for i in ids for e in (start(i,type='tool_use',name='add',id=str(i),input={}),change(i,partial_json='{"x":'),change(i,partial_json=str(i)+'}'))],'tool_use')
    >>> ct = cl([start(0,type='text',text=''),change(0,text='A'),change(0,text='B')],'end_turn')
    >>> def gm(ps,reason=None): return dict(candidates=[dict(content=dict(parts=ps),finishReason=reason)])
    >>> gc = [gm([dict(functionCall=dict(name='add',args=dict(x=i),id=str(i)),thoughtSignature='sig') for i in ids],'STOP')]
    >>> gt = [gm([dict(text='internal',thought=True),dict(text='A')]),gm([dict(text='B')],'STOP')]
    >>> gate = threading.Barrier(2,timeout=3)
    >>> def add(x:int):
    ...     gate.wait()
    ...     return x+1
    >>> tools = {'add':add}
    >>> task = ['compare',dict(mime='image/png',data='YWJj'),dict(mime='image/jpeg',data='ZGVm')]
    >>> def check(fn, first, last, host):
    ...     out=[]
    ...     agent=fn('model',key='test',stream=out.append,parallel=True,tools=tools)
    ...     with patch.object(api.opener,'open',side_effect=[sse(first),sse(first),sse(last)]) as http:
    ...         assert run(agent,task,tools=tools,approve=lambda a:not a['args']['x'])==('denied',())
    ...         status,log=run(agent,task,tools=tools,on_step=lambda *_:False)
    ...         assert status=='paused' and [r['result'] for r in log[0]['batch']]==[1,2]
    ...         assert run(agent,task,tools=tools,log=log)==('done',(*log,'AB'))
    ...         req=http.call_args.args[0]; body=json.loads(req.data)
    ...         assert out==['A','B'] and req.host==host and b'YWJj' in req.data and b'ZGVm' in req.data
    ...         if fn is gemini.gemini:
    ...             assert 'streamGenerateContent' in req.full_url and b'thoughtSignature' in req.data
    ...             assert [p['functionResponse']['id'] for p in body['contents'][-1]['parts']]==['0','1']
    ...         elif fn is claude.claude:
    ...             assert [p['tool_use_id'] for p in body['messages'][-1]['content']]==['0','1']
    ...         else:
    ...             assert [p['tool_call_id'] for p in body['messages'][-2:]]==['0','1']
    >>> check(gpt.gpt,calls,text,'api.openai.com')
    >>> check(qwen.qwen,calls,text,'dashscope.aliyuncs.com')
    >>> check(grok.grok,calls,text,'api.x.ai')
    >>> check(claude.claude,cc,ct,'api.anthropic.com')
    >>> check(gemini.gemini,gc,gt,'generativelanguage.googleapis.com')
    >>> for adapter, incomplete in [(gpt,text[:1]),(claude,ct[:-1]),(gemini,gt[:1])]:
    ...     try: adapter.decode(incomplete,lambda _:None)
    ...     except ValueError: pass
    ...     else: raise AssertionError('Accepted incomplete stream')

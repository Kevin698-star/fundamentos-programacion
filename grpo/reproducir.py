import motor as m,json,pathlib
def save(name,d):
 p=pathlib.Path(__file__).parent/(name+'.json')
 p.write_text(json.dumps(d,indent=2),encoding='utf8')
 assert json.loads(p.read_text())==d
h=m.Lab(dict(seed=26,start=14,horizon=1,group_size=2,epochs=1,optimizer='sgd',lr=.2,beta=0))
b=m.inference_experiment(h.snapshot(),'initial',4)
i=next(i for i,q in enumerate(b['queries']) if not q['rewards'][0] and sum(q['rewards'])==1)
b=m.inference_experiment(h.snapshot(),'initial',4,i)
save('Inferencia',b)
save('Manual',h.run_groups(1))
l=m.Lab()
s=l.run_groups(1)
save('Trazas',s)
f=l.run_groups(19)
save('Final',f)
r=m.replicate({},range(5),20)
save('Replicas',r)
assert f['history']==r['runs'][3]['history']

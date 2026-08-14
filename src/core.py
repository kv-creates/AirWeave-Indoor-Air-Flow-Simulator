import csv
def run(root):
 rooms=[('lab-a',2,1.1),('lab-b',1,.7),('classroom',3,1.4),('studio',1,.5)];rows=[]
 for room,vents,co2 in rooms:rows.append({'room':room,'vents':vents,'estimated_co2_risk':co2,'recommendation':'ADD_VENTILATION' if co2>1 else 'MONITOR'})
 p=root/'artifacts/ventilation_plan.csv';p.parent.mkdir(exist_ok=True)
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 return p

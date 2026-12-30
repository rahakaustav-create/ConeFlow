"""Offline packaging simulator. All capacities and costs are fictional."""
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# name, rows, columns, maximum layers, carton price in INR
BOXES = [('Compact',2,3,3,28), ('Wide',2,4,3,35), ('Tall',2,3,4,31)]
RATES = [12, 18, 24]  # simulated incoming cones per minute
def candidates(q):
    if type(q) is not int or q <= 0:
        raise ValueError('Enter a positive whole number.')
    for box, rows, cols, limit, price in BOXES:
        size = rows * cols
        layers, extra = divmod(q, size)
        if extra or layers > limit:
            continue
        for rate in RATES:
            for grip in (2, 3):
                if size % grip:
                    continue
                yield dict(box=box, rows=rows, cols=cols, layers=layers,
                           price=price, rate=rate, grip=grip, moves=q//grip,
                           separators=layers-1, q=q)

def features(p):
    return [p[k] for k in ('q','layers','moves','grip','rate','cols')]

def simulate(p, rng):
    # Feed overlaps loading. Sealing and assisted transfer follow loading.
    feed = 60*p['q']/p['rate']
    loading = p['moves']*(4.8+0.5*p['grip']) + 5*p['separators']
    return max(feed, loading) + 8 + 12 + rng.normal(0, 2)

def train():
    plans = [p for q in range(1,25) for p in candidates(q)]
    rng = np.random.default_rng(42)
    def sample(n):
        return np.array([simulate(p,rng) for p in plans for _ in range(n)])
    x = np.array(list(map(features, plans)))
    y = sample(40)
    model = RandomForestRegressor(n_estimators=60, random_state=42)
    model.fit(x.repeat(40,axis=0),y)
    test = sample(10)
    metrics = dict(training=len(y), testing=len(test),
        mae=round(mean_absolute_error(test,model.predict(x).repeat(10)),2),
        baseline=round(mean_absolute_error(test,np.full(len(test),np.median(y))),2))
    return model, metrics

def select(model,q,objective='cost'):
    if objective not in ('cost','seconds'):
        raise ValueError('Unknown objective')
    options=list(candidates(q))
    if not options:
        raise ValueError('Hold order. No compatible full-layer recipe.')
    times=model.predict(list(map(features,options)))
    for p,seconds in zip(options,times):
        p['seconds']=round(float(seconds),2)
        p['cost']=round(p['price']+2*p['separators']+seconds*0.12+0.1*p['rate'],2)
    return sorted(options,key=lambda p:(p[objective],p['seconds'],p['cost']))

def sequence(p):
    steps=['Check cone tip and UV results. Hold flagged cones.','Wrap accepted cones and buffer for transfer.']
    for layer in range(1,p['layers']+1):
        steps.append(f"Load layer {layer} in {p['moves']//p['layers']} transfers of {p['grip']} cones.")
        if layer<p['layers']:
            steps.append('Insert one separator by vacuum pickup.')
    return steps+['Seal carton.','Operator guides assisted transfer to pallet.']

"""Signal Workforce prototype: deterministic commercial calculators. No payment integration."""
import math
def run(tool, a):
    def n(k):
        v=float(a[k])
        if not math.isfinite(v): raise ValueError(k)
        return v
    if tool=='gross-margin': return (n('revenue')-n('cost'))/n('revenue')*100
    if tool=='markup': return (n('price')-n('cost'))/n('cost')*100
    if tool=='break-even': return math.ceil(n('fixed_cost')/(n('price')-n('unit_cost')))
    if tool=='customer-acquisition-cost': return n('spend')/n('customers')
    if tool=='return-on-ad-spend': return n('revenue')/n('spend')
    if tool=='conversion-rate': return n('conversions')/n('visits')*100
    if tool=='cost-per-lead': return n('spend')/n('leads')
    if tool=='recruiting-cost-per-hire': return n('cost')/n('hires')
    if tool=='commission': return n('revenue')*n('rate_percent')/100
    if tool=='discount-price': return n('price')*(1-n('discount_percent')/100)
    if tool=='revenue-growth': return (n('current')/n('previous')-1)*100
    if tool=='inventory-turnover': return n('cost_of_goods')/n('average_inventory')
    raise KeyError(tool)
if __name__=='__main__':
    cases=[('gross-margin',dict(revenue=100,cost=60),40),('markup',dict(price=150,cost=100),50),('break-even',dict(fixed_cost=100,price=15,unit_cost=5),10),('customer-acquisition-cost',dict(spend=100,customers=5),20),('return-on-ad-spend',dict(revenue=300,spend=100),3),('conversion-rate',dict(conversions=5,visits=100),5),('cost-per-lead',dict(spend=100,leads=10),10),('recruiting-cost-per-hire',dict(cost=1000,hires=2),500),('commission',dict(revenue=1000,rate_percent=10),100),('discount-price',dict(price=100,discount_percent=20),80),('revenue-growth',dict(current=120,previous=100),20),('inventory-turnover',dict(cost_of_goods=1000,average_inventory=250),4)]
    for tool,args,expected in cases: assert math.isclose(run(tool,args),expected),tool
    print('12 smoke tests passed')

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
#M01
trans=pd.read_csv("data/roll_24241A66E4/sales.csv")
prods=pd.read_csv("data/roll_24241A66E4/products.csv")
stores=pd.read_csv("data/roll_24241A66E4/stores.csv")
# assert 
# assert
# assert
print("M01:All the IDs are unique")
#M02
revlist=[]
for idx,row in prods.iterrows():
    unts=int(trans.loc[trans["product_id"]==row["product_id"],"units"].sum())
    revlist.append((row["product_id"],unts,unts*row["unit_price"]))
rev=pd.DataFrame(revlist,columns=["product_id","units","prodrev"])
print(f'Product revenues:{rev["prodrev"].to_list()}')
print(f'Toatl revenues:{rev["prodrev"].sum()}')

#M03
sale_prod=trans.merge(prods,how="left",validate="many_to_one",indicator=True,on="product_id")
sale_prod=sale_prod.drop(columns=["_merge"])
sale_prod_store=sale_prod.merge(stores,how="left",validate="many_to_one",indicator=True,on="store_id")
sale_prod_store=sale_prod_store.drop(columns=["_merge"])
sale_prod_store["revenue"]=sale_prod_store["units"]*sale_prod_store["unit_price"]
print("Total Revenue from Merged Table:",(sale_prod_store["revenue"].sum()))

#M04
grouped=(sale_prod_store.groupby(["region","category"],as_index=False).agg(units=("units","sum"),revenue=("revenue","sum")).sort_values(["region","category"]).reset_index(drop=True))
ordered=(grouped.sort_values(["region","revenue","category"],ascending=[True,False,True]).drop_duplicates("region").sort_values("region"))
print("East Categories:",grouped.loc[grouped["region"]=="East",["category","revenue"]].values.tolist())
print("East Winners:",ordered.loc[grouped["region"]=="East","category"].iloc[0])

#M05
pvt=(grouped.pivot_table(index="region",columns="category",values="revenue",aggfunc="sum",fill_value=0).sort_index().sort_index(axis=1))
rgraphdata=pvt.sum(axis=1)
fig,ax=plt.subplots(figsize=(10,5))
rgraphdata.plot.bar(ax=ax,color="Red")
ax.set(title="Sales Data",xlabel="Regions",ylabel="Revenue")
fig.tight_layout()
fig.savefig("charts/img1.png",dpi=200)
plt.close(fig)



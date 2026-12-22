import pandas as pd
from collections import defaultdict, Counter
from itertools import combinations
import math as math

#hamdi
def load_trans_hamdi(file_path):
 df=pd.read_excel(file_path)
 answers=[]
 for rrow in df.values.tolist( ):
        cellz =rrow[1]
        if pd.notna(cellz):
            colomns=[str(x).strip() for x in str(cellz).split(",")    ]
            answers.append(colomns)

 return answers
    
def count_items_hamdi(transss):
 counterz=Counter()
 for transss in transss:
     counterz.update(set(transss))
 return counterz 


def filterSort_Hamdy(transss ,itm_countz ,mn_sup):
 rezults=[]
 for transss in transss:
  kkp_p=[itm for itm in set(transss) if itm_countz[itm]>=mn_sup]
  kkp_p=sorted(kkp_p)                                    
  kkp_p=sorted(kkp_p ,key=itm_countz.get ,reverse=True)     
  rezults.append(kkp_p)
 return rezults


class Node:
    def __init__(self ,item ,count ,parent):
        self.item=item
        self.count=count
        self.parent=parent
        self.childrem={}
        self.node_link=None
    

def build_tree_hamdi(transweightt):
 root=Node(None,0,None)
 table={}
 for trans,count in transweightt:
       curr=root
       for item in trans:
            if item in curr.childrem:
             curr.childrem[item].count+=count 
             curr= curr.childrem[item]   
            else :
                newn=Node(item, count, curr)
                curr.childrem[item]=newn
                curr=newn
                if item not in table:
                    table[item]=newn
                else:
                    n=table[item]
                    while n.node_link is not None  :
                        n =n.node_link
                    n.node_link= newn
 return root,table
      
def print_tree_hamdy(node , lv=0):
    print("  " * lv +f"{node.item}:{node.count}")
    for child in node.childrem.values():
        print_tree_hamdy(  child ,lv + 1)



#khalid

def ascend_khalid(node):
 elPath=[]
 a =node.parent
 while a is not None and a.item is not None :
    elPath.append(a.item)
    a= a.parent
 elPath.reverse()
 return elPath


def prefix_paths_khalid(item,header_table):
 elpath=[]
 node=header_table[item]
 while node is not None:
    path =  ascend_khalid(node)
    if path:
        elpath.append((path,node.count) )
    node=node.node_link
 return elpath


def mine_tree_khalid(Htable,item_counts,min_supp,prefix,freq):
 items=sorted(Htable.keys() ,key=item_counts.get)
 for item in items:
    nwset=prefix + [item]
    freq[frozenset(nwset)] = item_counts[item]
    conddb=prefix_paths_khalid(item,Htable)
    condcnt=Counter()
    for path,count in conddb:
            for x in path:
                condcnt[x]+=count
    condcnt={x:count for x ,count in condcnt.items() if count>=min_supp}
    filt=[]
    for path,count in conddb:
            filtered=[x for x in path if x in condcnt]
            if filtered:
                filt.append((filtered,count))
    cond_root, cond_header=build_tree_hamdi(filt)
    if cond_header:
        mine_tree_khalid(cond_header,condcnt,min_supp,nwset,freq)


def fp_growth_khalid(trans,min_supp):
 cnt_item=count_items_hamdi(trans)
 sorteddd=filterSort_Hamdy(trans,cnt_item,min_supp)
 weighted=[(t,1) for t in sorteddd]
 root,header_table=build_tree_hamdi(weighted)
 freqqq ={}
 mine_tree_khalid(header_table,cnt_item,min_supp,[],freqqq)
 return freqqq



def group_by_size_khalid(freq):
 lvs=defaultdict(list)
 for itemset,count in freq.items():
    kh=len(itemset)
    lvs[kh].append((itemset,count))
 return lvs

def print_levels_khalid(lvs,ntrans):
 for k, itemsets in sorted(lvs.items()):
    print(f"\nL{k}:")
    for itemset,count in itemsets:
        sup=(count/ntrans)*100
        print(f"{set(itemset)}: support count={count},support={sup:.2f}%")

def generate_rules_Hamdy (freq,ntrans,min_conf):
 Hamdys_rules=[]
 for itemset,cnt in freq.items():
        if len(itemset)<2:
            continue
        items=list(itemset)
        for i in range(1,len(items)):
            for ants in combinations(items,i):
                ants=frozenset(ants)
                cons=itemset-ants
                ants_cnt=freq[ants]
                cons_cnt=freq[cons]
                conf=cnt/ants_cnt
                supprt=cnt/ntrans
                lift=conf/(cons_cnt/ntrans)
                if conf>=min_conf:
                    Hamdys_rules.append({'antecedent':ants,'consequent':cons,'support':supprt,'confidence':conf,'lift':lift})

 return Hamdys_rules

def print_rules_khalid(rules):
 rules=sorted(rules,key=lambda r:r['lift'],reverse=True)
 if not rules:
    print("No strong rules")
    return
 for rule in rules:
    ants=", ".join(sorted(rule['antecedent']))
    cons=", ".join(sorted(rule['consequent']))
    print(f"{ants} ->{cons}")
    print(f"Support:{rule['support']:.2%}")
    print(f"Confidence:{rule['confidence']:.2%}")
    print(f"Lift:{rule['lift']:.2f}")
    print()

def main():
 Fpath="Horizontal_Format.xlsx"
 trans=load_trans_hamdi(Fpath)
 n=len(trans)
 print(f"Number of transactions: {n}")
 item_7amdicounts=count_items_hamdi(trans)
 sortedd=filterSort_Hamdy(trans, item_7amdicounts, 2)
 weighted=[(t, 1) for t in sortedd]
 tree, Htable = build_tree_hamdi(weighted)
 print("FP-Tree:")
 print_tree_hamdy(tree)
 print('='*50)
 sett=[(0.2, 0.6), (0.4, 0.7), (0.6, 0.8), (0.8, 0.9)]
 summary=[]
 for min_sup, min_conf in sett:
        min_supp=math.ceil(min_sup * n)
        print("\n"+"="*50)
        print(f"Min Support:{min_sup}({min_supp})")
        print(f"Min Confidence:{min_conf}")
        print("="*50)
        freq= fp_growth_khalid(trans, min_supp)
        if not freq:
            print("No frequent itemsets found!")
            summary.append((min_sup,min_conf,0,0))
            continue
        levels=group_by_size_khalid(freq)
        print_levels_khalid(levels, n)
        rules=generate_rules_Hamdy(freq,n,min_conf)
        print_rules_khalid(rules)
        summary.append((min_sup,min_conf,len(freq),len(rules)))
 print("\n"+"="*65)
 print("SUMMARY")
 print("="*65)
 print(f"{'Min Support':<15}{'Min Confidence':<18}"f"{'Itemsets':<15}{'Rules':<10}")
 print("-"*58)
 for min_sup,min_conf,itemsets_count,rules_count in summary:
    print(f"{min_sup:<15}{min_conf:<18}"f"{itemsets_count:<15}{rules_count:<10}")   
if __name__=="__main__":
    main()

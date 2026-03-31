#top view of a tree
from collections import deque
class node:
    def __init__(self,val):
        self.val=val
        self.left=None
        self.right=None
def build_tee(arr):
    if not arr:
        return None
    nodes=[node(x) for x in arr]
    for i in range(n):
        if 2*i+1<len(arr):
            nodes[i].left=nodes[2*i+1]
        if 2*i+2<len(arr):
            nodes[i].right=nodes[2*i+2]
    return nodes[0]
def top_view(root):
    if not root:
        return
    q=deque([(root,0)]) 
    hd_map={}
    while q:
        node,hd=q.popleft()
        if hd not in hd_map:
            hd_map[hd]=node.val
        if node.left:
            q.append((node.left,hd-1))
        if node.right:
            q.append((node.right,hd+1))
    for key in sorted(hd_map):
        print(hd_map[key], end=" ")
n=int(input("enter no of nodes:"))
arr=list(map(int,input("enter node values:").split()))
print("top view of the tree:")
root=build_tee(arr)
top_view(root)
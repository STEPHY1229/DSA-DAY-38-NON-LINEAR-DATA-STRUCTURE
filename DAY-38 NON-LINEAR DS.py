#                  NON-LINEAR DATA STRUCTURES

# 1. Trees
# 2. Graphs

# FOLLOW NOTES

# Create a Binary Tree with user defined Nodes where the root: 11 left is 12 right is 13

'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
root_value=int(input("Enter Root Value:"))
root=node(root_value)
left_value=int(input("Enter Left Value:"))
root.left=node(left_value)
right_value=int(input("Enter Right Value:"))
root.right=node(right_value)
print("\nTree Created Successfully!!!!!")
print("Root:",root.data)
print("Left Child:",root.left.data)
print("Right Child:",root.right.data)'''


# IN-ORDER TRAVERSAL OF A TREE

'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None 

def inorder(root):
    if root:
        inorder(root.left)
        print(root.data,end=" ")
        inorder(root.right)

       
root=node(int(input("Enter Root:")))
root.left=node(int(input("Enter Left:")))
root.right=node(int(input("Enter Right:")))
print("Inorder Traversal:",inorder(root))'''



# IN-ORDER TRAVERSAL OF A TREE

'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None 
        
def preorder(root):
    if root:
        print(root.data,end=" ")
        inorder(root.left)
        inorder(root.right)

         
root=node(int(input("Enter Root:")))
root.left=node(int(input("Enter Left:")))
root.right=node(int(input("Enter Right:")))
print("Preorder Traversal:",preorder(root))'''



# IN-ORDER TRAVERSAL OF A TREE

'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None 
        
def postorder(root):
    if root:
        inorder(root.left)
        inorder(root.right)
        print(root.data,end=" ")
            
root=node(int(input("Enter Root:")))
root.left=node(int(input("Enter Left:")))
root.right=node(int(input("Enter Right:")))
print("Post-Order Traversal:",postorder(root))'''
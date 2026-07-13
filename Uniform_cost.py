import numpy as np
class QueueFrontier:
    def __init__(self) -> None: 
        self.items = []
    def add(self, item):
        self.items.append(item)
    def remove(self):
        if self.isEmpty():
            print("Empty")
        else:
            return self.items.pop(0)
    def isEmpty(self):
        return len(self.items) == 0
    def contains_state(self, state):
        return any((node.state[0] == state[0]).all() for node in self.items )
class Node:
    def __init__(self,state,parent,action,cost):
        self.state=state 
        self.parent=parent
        self.action=action
        self.cost=cost
    


class puzzle:
    def __init__(self,start,goal,startindex,goalindex):
        self.start= [start, startindex]
        self.goal=[goal,goalindex]
        self.solution=None
        self.explored=[]

    def nextstates(self, state):
        mat, (row,col) = state
        results= []
        if row>0:
            mat1=np.copy(mat)
            mat1[row][col]=mat1[row-1][col]
            mat1[row-1][col]=0
            results.append(('up',[mat1, (row-1,col)]))
        if col>0:
            mat1= np.copy(mat)
            mat1[row][col]= mat1[row][col - 1]
            mat1[row][col-1]=0
            results.append(('left', [mat1, (row,col-1)]))
        if row <2:
            mat1=np.copy(mat)
            mat1[row][col]=mat1[row+1][col]
            mat1[row+1][col]=0
            results.append(('down',[mat1, (row+1,col)]))
        if col<2:
            mat1= np.copy(mat)
            mat1[row][col]= mat1[row][col + 1]
            mat1[row][col+1]=0
            results.append(('right', [mat1, (row,col+1)]))

        return results
        

    def does_not_contain_state(self, state):
        for st in self.explored:
            if(st[0] == state[0]).all():
                return False
        return True
    
    def solve(self):
        global step_cost
        start=Node(state=self.start,parent=None,action=None,cost=0)
        frontier=QueueFrontier()
        frontier.add(start)
        step_cost=0
        
        while True:
            if frontier.isEmpty():
                raise Exception("no solution")
            
            node= frontier.remove()
            
            if (node.state[0]==self.goal[0]).all():
                actions=[]
                cells=[]
                while node.parent is not None:
                    actions.append(node.action)
                    cells.append(node.state)
                    node=node.parent
                actions.reverse()
                cells.reverse()
                self.solution = (actions, cells)
                return
            
            self.explored.append(node.state)
            
            for action,state in self.nextstates(node.state):
                if not frontier.contains_state(state) and self.does_not_contain_state(state):
                    child = Node(state, node, action,node.cost+1)
                    frontier.add(child)
                    step_cost=node.cost


    def print(self):
        solution = self.solution if self.solution is not None else None
        print("Start State:\n",self.start[0],"\n")
        print("Goal State:\n",self.goal[0], "\n")
        for action, cell in zip(solution[0], solution[1]):
            print("action: ",action,"\n",cell[0],"\n")
        print("Goal Reached") 
        print("Step Cost: ",step_cost)


start=np.array([['a','c','b'],['b','a','c']])
goal=np.array([['a','b','c'],['b','c','a']])
startindex=(1,0)
goalindex=(1,1)
p=puzzle(start,goal,startindex,goalindex)

p.solve()
p.print()
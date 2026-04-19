
'''

    Sokoban assignment


The functions and classes defined in this module will be called by a marker script. 
You should complete the functions and classes according to their specified interfaces.

No partial marks will be awarded for functions that do not meet the specifications
of the interfaces.

You are NOT allowed to change the defined interfaces.
In other words, you must fully adhere to the specifications of the 
functions, their arguments and returned values.
Changing the interfacce of a function will likely result in a fail 
for the test of your code. This is not negotiable! 

You have to make sure that your code works with the files provided 
(search.py and sokoban.py) as your code will be tested 
with the original copies of these files. 

Last modified by 2021-08-17  by f.maire@qut.edu.au
- clarifiy some comments, rename some functions
  (and hopefully didn't introduce any bug!)

'''

# You have to make sure that your code works with 
# the files provided (search.py and sokoban.py) as your code will be tested 
# with these files
import search 
import sokoban

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -


def my_team():
    '''
    Return the list of the team members of this assignment submission as a list
    of triplet of the form (student_number, first_name, last_name)
    
    '''
    return [(11274573, 'Oscar', 'Burrell'),(10480820,'Horea', 'Pocol'), (10795766, 'Bennette', 'Benoy')]
    

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -




def find_taboo_cells(warehouse):
    '''
    Find the taboo cells. A taboo cell is one where placing a box would make 
    the puzzle unsolvable

    Applies 2 rules:
    
    Rule 1:
    non-target corcer cells are taboo.

    Rule 2:
    cells between two taboo corners are are taboo if they all hug the same wall
    and none are target cells.
    
    @param warehouse: A Warehouse object
    @return: a set of (x,y) tuples representing taboo cells
    '''
    walls = set(warehouse.walls)
    targets = set(warehouse.targets)

    # use dfs to find cells the worker can reach from its initial position
    # do this to ignore cells outside the warehouse which are unreachable
    inside = set()
    cells_to_search = [warehouse.worker]
    while cells_to_search:
        cell = cells_to_search.pop()
        if cell in inside or cell in walls:
            continue
        inside.add(cell)
        x, y = cell
        cells_to_search.append((x-1, y))
        cells_to_search.append((x+1, y))
        cells_to_search.append((x, y-1))
        cells_to_search.append((x, y+1))

    # a cell is a corner if it has a wall above or below and a wall left or right
    def is_corner(x, y):
        vert = (x, y-1) in walls or (x, y+1) in walls
        horiz = (x-1, y) in walls or (x+1, y) in walls
        return vert and horiz

    # Rule 1
    # non-target corners are taboo
    taboo = set()
    for (x, y) in inside:
        if (x, y) in targets:
            continue
        if is_corner(x, y):
            taboo.add((x, y))

    # Rule 2
    # taboo if none of cells between two taboo corners is a target and every
    # cell hugs the same wall

    # get bounding box
    max_x = max(wall[0] for wall in walls)
    max_y = max(wall[1] for wall in walls)

    # scan horizontally for each row, check cells between pairs of corners
    for y in range(max_y + 1):
        row = [(x, y) for x in range(max_x + 1) if (x, y) in inside]
        for i in range(len(row)):
            for j in range(i+1, len(row)):
                c1 = row[i]
                c2 = row[j]
                if c1 not in taboo or c2 not in taboo:
                    continue
                x1 = c1[0]
                x2 = c2[0]
                # check every cell between the corners
                bad = False
                wall_above = True
                for x in range(x1, x2+1):
                    if (x, y) in targets or (x, y) in walls:
                        bad = True
                        break
                    if (x, y-1) not in walls:
                        wall_above = False
                wall_below = True
                if not bad:
                    for x in range(x1, x2+1):
                        if (x, y+1) not in walls:
                            wall_below = False
                            break
                if not bad and (wall_above or wall_below):
                    for x in range(x1, x2+1):
                        taboo.add((x, y))

    # scan vertically for each column, check cells between pairs of corners
    for x in range(max_x + 1):
        col = [(x, y) for y in range(max_y + 1) if (x, y) in inside]
        for i in range(len(col)):
            for j in range(i+1, len(col)):
                c1 = col[i]
                c2 = col[j]
                if c1 not in taboo or c2 not in taboo:
                    continue
                y1 = c1[1]
                y2 = c2[1]
                bad = False
                wall_left = True
                for y in range(y1, y2+1):
                    if (x, y) in targets or (x, y) in walls:
                        bad = True
                        break
                    if (x-1, y) not in walls:
                        wall_left = False
                wall_right = True
                if not bad:
                    for y in range(y1, y2+1):
                        if (x+1, y) not in walls:
                            wall_right = False
                            break
                if not bad and (wall_left or wall_right):
                    for y in range(y1, y2+1):
                        taboo.add((x, y))

    return taboo


# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -


def taboo_cells(warehouse):
    '''  
    Identify the taboo cells of a warehouse. A "taboo cell" is by definition
    a cell inside a warehouse such that whenever a box get pushed on such 
    a cell then the puzzle becomes unsolvable. 
    
    Cells outside the warehouse are not taboo. It is a fail to tag one as taboo.
    
    When determining the taboo cells, you must ignore all the existing boxes, 
    only consider the walls and the target  cells.  
    Use only the following rules to determine the taboo cells;
     Rule 1: if a cell is a corner and not a target, then it is a taboo cell.
     Rule 2: all the cells between two corners along a wall are taboo if none of 
             these cells is a target.
    
    @param warehouse: 
        a Warehouse object with a worker inside the warehouse

    @return
       A string representing the warehouse with only the wall cells marked with 
       a '#' and the taboo cells marked with a 'X'.  
       The returned string should NOT have marks for the worker, the targets,
       and the boxes.  
    '''
    taboo = find_taboo_cells(warehouse)
    walls = set(warehouse.walls)
    
    max_x = max(wall[0] for wall in walls)
    max_y = max(wall[1] for wall in walls)

    lines = []
    for y in range(max_y + 1):
        line = ''
        for x in range(max_x + 1):
            if (x, y) in walls:
                line += '#'
            elif (x, y) in taboo:
                line += 'X'
            else:
                line += ' '
        lines.append(line)
    return '\n'.join(lines)



# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -


class SokobanPuzzle(search.Problem):
    '''
    An instance of the class 'SokobanPuzzle' represents a Sokoban puzzle.
    An instance contains information about the walls, the targets, the boxes
    and the worker.

    Your implementation should be fully compatible with the search functions of 
    the provided module 'search.py'. 
    
    '''
    
    #
    #         "INSERT YOUR CODE HERE"
    #
    #     Revisit the sliding puzzle and the pancake puzzle for inspiration!
    #
    #     Note that you will need to add several functions to 
    #     complete this class. For example, a 'result' method is needed
    #     to satisfy the interface of 'search.Problem'.
    #
    #     You are allowed (and encouraged) to use auxiliary functions and classes

    
    def __init__(self, warehouse):
        '''
        Set up the search problem from a Warehouse object

        @param warehouse: a Warehouse object
        '''
        self.walls = set(warehouse.walls)
        self.targets = set(warehouse.targets)
        self.weights = tuple(warehouse.weights)

        # compute taboo cells to prune search
        self.taboo = find_taboo_cells(warehouse)

        self.initial = (warehouse.worker, tuple(warehouse.boxes))

    def actions(self, state):
        '''
        Returns the list of legal actions from the given state.

        @param state: a (worker, boxes) tuple        
        @return: list of action strings "Up", "Down", "Left", and "Right"
        '''

        worker, boxes = state
        pos_x, pos_y = worker
        box_set = set(boxes)
        legal_moves = []  # list of legal actions

        # up
        if (pos_x, pos_y-1) not in self.walls:
            if (pos_x, pos_y-1) in box_set:
                # if box is pushed, check the cell above the box
                if (pos_x, pos_y-2) not in self.walls and (pos_x, pos_y-2) not in box_set and (pos_x, pos_y-2) not in self.taboo:
                    legal_moves.append('Up')
            else:
                legal_moves.append('Up')

        # down
        if (pos_x, pos_y+1) not in self.walls:
            if (pos_x, pos_y+1) in box_set:
                # if box is pushed, check the cell below the box
                if (pos_x, pos_y+2) not in self.walls and (pos_x, pos_y+2) not in box_set and (pos_x, pos_y+2) not in self.taboo:
                    legal_moves.append('Down')
            else:
                legal_moves.append('Down')

        # left
        if (pos_x-1, pos_y) not in self.walls:
            if (pos_x-1, pos_y) in box_set:
                # if box is pushed, check the cell left of the box
                if (pos_x-2, pos_y) not in self.walls and (pos_x-2, pos_y) not in box_set and (pos_x-2, pos_y) not in self.taboo:
                    legal_moves.append('Left')
            else:
                legal_moves.append('Left')

        # right
        if (pos_x+1, pos_y) not in self.walls:
            if (pos_x+1, pos_y) in box_set:
                # if box is pushed, check the cell right of the box
                if (pos_x+2, pos_y) not in self.walls and (pos_x+2, pos_y) not in box_set and (pos_x+2, pos_y) not in self.taboo:
                    legal_moves.append('Right')
            else:
                legal_moves.append('Right')

        return legal_moves
    
    def result(self, state, action):
        '''
        Return the state that results from executing the given action.

        @param state: a (worker, boxes) tuple
        @param action: "Up", "Down", "Left" or "Right"
        @return: a new (worker, boxes) tuple with the resulting state
        '''

        worker, boxes = state
        x, y = worker

        # convert action to direction offset
        if action == 'Up':
            dx, dy = 0, -1
        elif action == 'Down':
            dx, dy = 0, 1
        elif action == 'Left':
            dx, dy = -1, 0
        elif action == 'Right':
            dx, dy = 1, 0

        new_worker = (x + dx, y + dy)

        # check if new cell has box, if so push box in same direction
        new_boxes = list(boxes) 
        for i in range(len(new_boxes)):
            if new_boxes[i] == new_worker:
                bx, by = new_boxes[i]
                new_boxes[i] = (bx + dx, by + dy)
                break

        return (new_worker, tuple(new_boxes))
    
    
    def goal_test(self, state):
        '''
        Returns True if every box is on a target cell
        
        @param state: a (worker, boxes) tuple
        @return: a boolean if goal is achieved
        '''
        worker, boxes = state
        return set(boxes) == self.targets
    
    def path_cost(self, c, state1, action, state2):
        '''
        Return the cost of reaching state2 from state1 from given action

        @param c: cost accumulated to reach state1
        @param state1: the state before the action
        @param action: the action taken
        @param state2: the state after the action
        @return: total path cost to reach state2
        '''

        boxes1 = state1[1]
        boxes2 = state2[1]

        # find the box with change position
        for i in range(len(boxes1)):
            if boxes1[i] != boxes2[i]:
                return c + 1 + self.weights[i]
        # no box moved
        return c + 1
    
    def h(self, n):
        '''
        Admissible heuristic estimating the remaining cost to a goal state.
        
        For each off target box with weight w, the minimum manhatten distance to any target cell
        multiplied by (1+w). 
        
        The manhatten distance from the worker to the nearest off taget box
        
        @param n: a node
        @return: the lower bound estimate of remaining cost
        '''

        worker, boxes = n.state
        total = 0

        # build a list of targets
        target_list = list(self.targets)

        # afor each box not yet on a target, add the weighted manhattan distance
        # to its nearest target
        for i in range(len(boxes)):
            bx, by = boxes[i]
            if (bx, by) in self.targets:
                continue
            w = self.weights[i]
            best = None
            for (tx, ty) in target_list:
                d = abs(bx - tx) + abs(by - ty)
                if best is None or d < best:
                    best = d
            total += best * (1 + w)

        # add worker to nearest off target box manhatten distance
        # -1 as first step is the already counted push
        worker_extra = None
        for i in range(len(boxes)):
            if boxes[i] in self.targets:
                continue
            d = abs(boxes[i][0] - worker[0]) + abs(boxes[i][1] - worker[1])
            if worker_extra is None or d < worker_extra:
                worker_extra = d
        if worker_extra is not None and worker_extra > 0:
            total += worker_extra - 1

        return total

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

def check_elem_action_seq(warehouse, action_seq):
    '''
    
    Determine if the sequence of actions listed in 'action_seq' is legal or not.
    
    Important notes:
      - a legal sequence of actions does not necessarily solve the puzzle.
      - an action is legal even if it pushes a box onto a taboo cell.
        
    @param warehouse: a valid Warehouse object

    @param action_seq: a sequence of legal actions.
           For example, ['Left', 'Down', Down','Right', 'Up', 'Down']
           
    @return
        The string 'Impossible', if one of the action was not valid.
           For example, if the agent tries to push two boxes at the same time,
                        or push a box into a wall.
        Otherwise, if all actions were successful, return                 
               A string representing the state of the puzzle after applying
               the sequence of actions.  This must be the same string as the
               string returned by the method  Warehouse.__str__()
    '''
    
    walls = set(warehouse.walls)
    worker = warehouse.worker
    boxes = list(warehouse.boxes)

    for action in action_seq:
        x, y = worker
        # offset for this action
        if action == 'Up':
            dx, dy = 0, -1
        elif action == 'Down':
            dx, dy = 0, 1
        elif action == 'Left':
            dx, dy = -1, 0
        elif action == 'Right':
            dx, dy = 1, 0
        else:
            return 'Impossible'

        new_worker = (x + dx, y + dy)
        # walking into a wall is illegal
        if new_worker in walls:
            return 'Impossible'
        # if there is a box in front, attempt to push it
        if new_worker in boxes:
            bx, by = new_worker
            new_box = (bx + dx, by + dy)
            # pushing into a wall or into another box is illegal
            if new_box in walls or new_box in boxes:
                return 'Impossible'
            i = boxes.index(new_worker)
            boxes[i] = new_box
        worker = new_worker

    #remake the warehouse with updates positions and return its string
    new_wh = warehouse.copy(worker=worker, boxes=boxes)
    return new_wh.__str__()


# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

def solve_weighted_sokoban(warehouse):
    '''
    This function analyses the given warehouse.
    It returns the two items. The first item is an action sequence solution. 
    The second item is the total cost of this action sequence.
    
    @param 
     warehouse: a valid Warehouse object

    @return
    
        If puzzle cannot be solved 
            return 'Impossible', None
        
        If a solution was found, 
            return S, C 
            where S is a list of actions that solves
            the given puzzle coded with 'Left', 'Right', 'Up', 'Down'
            For example, ['Left', 'Down', Down','Right', 'Up', 'Down']
            If the puzzle is already in a goal state, simply return []
            C is the total cost of the action sequence C

    '''
    
    problem = SokobanPuzzle(warehouse)

    goal_node = search.astar_graph_search(problem)

    if goal_node is None:
        return 'Impossible', None

    return goal_node.solution(), goal_node.path_cost


# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -


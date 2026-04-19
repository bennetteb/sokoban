import mySokobanSolver as solver
from sokoban import Warehouse
import search as search
import unittest #test framework

class testTabooCells(unittest.TestCase):
    
    def test_output(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/tabooCells/corners.txt")
        answer = solver.taboo_cells(wh)
        self.assertTrue((type(answer) is str),'Expected Answer is of type str (for string), however the actual answer is of type \n{}'.format(type(answer)))
        print("test_taboo_output passed! :)")

    #does it mark out corners correctly (rule 1)
    def test_corners(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/tabooCells/corners.txt")
        expected_answer = '####\n#X #\n#XX#\n####'
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_taboo_corners passed! :)")

    #does it mark out corridors correctly (rule 2)
    def test_corridors(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/tabooCells/corridors.txt")
        expected_answer = '#####\n#  X#\n#  X#\n#  X#\n#  X#\n#XXX#\n#####'
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_taboo_corridors passed! :)")
    
    #does it ignore outside blocks
    def test_outside(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/tabooCells/outside.txt")
        expected_answer = '#######\n#  #  #\n#X #  #\n####  #\n#      \n#######'
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_taboo_outside passed! :)")

    #shape testing segments
    def test_verticleLine(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/tabooCells/verticleLine.txt")
        expected_answer = '###\n# #\n# #\n# #\n#X#\n###'
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_taboo_verticleLine passed! :)")

    def test_horizontalLine(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/tabooCells/horizontalLine.txt")
        expected_answer = '######\n#X   #\n######'
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_taboo_horizontalLine passed! :)")
    
    def test_plus(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/tabooCells/plus.txt")
        expected_answer = '   ###   \n   # #   \n   # #   \n#### ####\n#X     X#\n#### ####\n   #X#   \n   ###   '
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_taboo_plus passed! :)")

    def test_u(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/tabooCells/u.txt")
        expected_answer = "#######   #######\n#XXXXX#   #X    #\n#X    #   #     #\n#X    #   #     #\n#X    #   #     #\n#X    X# #X    X#\n #X    X#X    X# \n  #XXXXXXXXXXX#  \n   ###########   "
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_taboo_u passed! :)")
     
    #actual warehouse layout problem testing, 1 from each category of easy,medium,hard,impossible
    def test_easy(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/tabooCells/warehouse_09.txt")
        expected_answer = "##### \n#  X##\n#X  X#\n##X  #\n ##X #\n  ## #\n   ###"
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_taboo_easyWarehouse passed! :)")
    
    def test_medium(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/tabooCells/warehouse_147.txt")
        expected_answer = "       #####\n########XXX#\n#        # #\n#X ###X    #\n##   X#XXXX#\n #    X#####\n #X # X#    \n ## # X#    \n  #XXX##    \n  #####     "
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_taboo_mediumWarehouse passed! :)")
    
    def test_hard(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/tabooCells/warehouse_111.txt")
        expected_answer = "######   \n#XXXX####\n#X      #\n#X      #\n######  #\n  #XX# X#\n  #X   ##\n  #X   X#\n  #X   X#\n  ##  #X#\n   #XXXX#\n   ######"
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_taboo_hardWarehouse passed! :)")

    
    def test_impossible(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/tabooCells/warehouse_5n.txt")
        expected_answer = " #### #### \n##XX###XX##\n#X  #X#  X#\n#X       X#\n###     ###\n #XXXXXXX# \n###########"
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_taboo_impossibleWarehouse passed! :)")

    
class testCheckElemActionSeq(unittest.TestCase):
    #test legal inputs
    def test_unknown_direction(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/checkElemActionSeq/box.txt")
        action_seq = ['U']
        expected_answer = "Impossible"
        actual_answer = solver.check_elem_action_seq(wh, action_seq)
        self.assertEqual(expected_answer, actual_answer, 'Expected output is:\n{}\nhowever the actual output is:\n{}'.format(expected_answer, actual_answer))
        print("test_checkElem_unknown_direction passed! :)")
    
    
    def test_no_direction(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/checkElemActionSeq/box.txt")
        action_seq = [None]
        expected_answer = "Impossible"
        actual_answer = solver.check_elem_action_seq(wh, action_seq)
        self.assertEqual(expected_answer, actual_answer, 'Expected output is:\n{}\nhowever the actual output is:\n{}'.format(expected_answer, actual_answer))
        print("test_checkElem_no_direction passed! :)")

    #test basic up down left right on valid sequence
    def test_legal_up(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/checkElemActionSeq/box.txt")
        action_seq = ['Up']
        expected_answer = "#####\n# @*#\n#   #\n#   #\n#####"
        actual_answer = solver.check_elem_action_seq(wh, action_seq)
        self.assertEqual(expected_answer, actual_answer, 'Expected output is:\n{}\nhowever the actual output is:\n{}'.format(expected_answer, actual_answer))
        print("test_checkElem_legal_up passed! :)")

    def test_legal_down(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/checkElemActionSeq/box.txt")
        action_seq = ['Down']
        expected_answer = "#####\n#  *#\n#   #\n# @ #\n#####"
        actual_answer = solver.check_elem_action_seq(wh, action_seq)
        self.assertEqual(expected_answer, actual_answer, 'Expected output is:\n{}\nhowever the actual output is:\n{}'.format(expected_answer, actual_answer))
        print("test_checkElem_legal_down passed! :)")

    def test_legal_left(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/checkElemActionSeq/box.txt")
        action_seq = ['Left']
        expected_answer = "#####\n#  *#\n#@  #\n#   #\n#####"
        actual_answer = solver.check_elem_action_seq(wh, action_seq)
        self.assertEqual(expected_answer, actual_answer, 'Expected output is:\n{}\nhowever the actual output is:\n{}'.format(expected_answer, actual_answer))
        print("test_checkElem_legal_left passed! :)")

    def test_legal_right(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/checkElemActionSeq/box.txt")
        action_seq = ['Right']
        expected_answer = "#####\n#  *#\n#  @#\n#   #\n#####"
        actual_answer = solver.check_elem_action_seq(wh, action_seq)
        self.assertEqual(expected_answer, actual_answer, 'Expected output is:\n{}\nhowever the actual output is:\n{}'.format(expected_answer, actual_answer))
        print("test_checkElem_legal_right passed! :)")
    
    #test impossible moves 
    def test_walk_into_wall(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/checkElemActionSeq/box.txt")
        action_seq = ['Left','Left']
        expected_answer = "Impossible"
        actual_answer = solver.check_elem_action_seq(wh, action_seq)
        self.assertEqual(expected_answer, actual_answer, 'Expected output is:\n{}\nhowever the actual output is:\n{}'.format(expected_answer, actual_answer))
        print("test_checkElem_walk_into_wall passed! :)")

    def test_push_2_box(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/checkElemActionSeq/box2.txt")
        action_seq = ['Up']
        expected_answer = "Impossible"
        actual_answer = solver.check_elem_action_seq(wh, action_seq)
        self.assertEqual(expected_answer, actual_answer, 'Expected output is:\n{}\nhowever the actual output is:\n{}'.format(expected_answer, actual_answer))
        print("test_checkElem_no_push_2_box passed! :)")

    def test_push_box_into_wall(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/checkElemActionSeq/box.txt")
        action_seq = ['Right','Up']
        expected_answer = "Impossible"
        actual_answer = solver.check_elem_action_seq(wh, action_seq)
        self.assertEqual(expected_answer, actual_answer, 'Expected output is:\n{}\nhowever the actual output is:\n{}'.format(expected_answer, actual_answer))
        print("test_checkElem_box_into_wall passed! :)")

    #check if pushing box into taboo cell is valid
    def test_push_box_into_taboo(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/checkElemActionSeq/box2.txt")
        action_seq = ['Right','Up','Left','Left']
        expected_answer = "#######\n#     #\n#  $ .#\n#$@  .#\n#     #\n#######"
        actual_answer = solver.check_elem_action_seq(wh, action_seq)
        self.assertEqual(expected_answer, actual_answer, 'Expected output is:\n{}\nhowever the actual output is:\n{}'.format(expected_answer, actual_answer))
        print("test_checkElem_push_box_into_taboo passed! :)")

    #multi step solutions
    def test_warehouse(self):
        wh = Warehouse()
        wh.load_warehouse("sokoban/testing/checkElemActionSeq/warehouse_01.txt")
        action_seq = ['Right', 'Right','Down']
        expected_answer = '####  \n# .#  \n#  ###\n#*   #\n#  $@#\n#  ###\n####  '
        actual_answer = solver.check_elem_action_seq(wh, action_seq)
        self.assertEqual(expected_answer, actual_answer, 'Expected output is:\n{}\nhowever the actual output is:\n{}'.format(expected_answer, actual_answer))
        print("test_checkElem_warehouse_easy passed! :)")

if __name__ == "__main__":
    unittest.main(exit=False)




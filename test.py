import mySokobanSolver as solver
from sokoban import Warehouse
import search as search
import unittest #test framework

class testTabooCells(unittest.TestCase):
    def test_input(self):
        wh = Warehouse()
        wh.load_warehouse("./testing/tabooCells/corners.txt")
        self.assertIsInstance(wh, Warehouse, 'Expected Answer is input obj is of class Warehouse, however the actual answer is \n{}'.format(type(wh)))
        print("test_output passed! :)")

    def test_output(self):
        wh = Warehouse()
        wh.load_warehouse("./testing/tabooCells/corners.txt")
        answer = solver.taboo_cells(wh)
        self.assertTrue((type(answer) is str),'Expected Answer is of type str (for string), however the actual answer is of type \n{}'.format(type(answer)))
        print("test_output passed! :)")

    #does it mark out corners correctly (rule 1)
    def test_corners(self):
        wh = Warehouse()
        wh.load_warehouse("./testing/tabooCells/corners.txt")
        expected_answer = '####\n#X #\n#XX#\n####'
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_corners passed! :)")

    #does it mark out corridors correctly (rule 2)
    def test_corridors(self):
        wh = Warehouse()
        wh.load_warehouse("./testing/tabooCells/corridors.txt")
        expected_answer = '#####\n#  X#\n#  X#\n#  X#\n#  X#\n#XXX#\n#####'
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_corridors passed! :)")
    
    #does it ignore outside blocks
    def test_outside(self):
        wh = Warehouse()
        wh.load_warehouse("./testing/tabooCells/outside.txt")
        expected_answer = '#######\n#  #  #\n#X #  #\n####  #\n#      \n#######'
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_outside passed! :)")

    #shape testing segments
    def test_verticleLine(self):
        wh = Warehouse()
        wh.load_warehouse("./testing/tabooCells/verticleLine.txt")
        expected_answer = '###\n# #\n# #\n# #\n#X#\n###'
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_verticleLine passed! :)")

    def test_horizontalLine(self):
        wh = Warehouse()
        wh.load_warehouse("./testing/tabooCells/horizontalLine.txt")
        expected_answer = '######\n#X   #\n######'
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_horizontalLine passed! :)")
    
    def test_plus(self):
        wh = Warehouse()
        wh.load_warehouse("./testing/tabooCells/plus.txt")
        expected_answer = '   ###   \n   # #   \n   # #   \n#### ####\n#X     X#\n#### ####\n   #X#   \n   ###   '
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_plus passed! :)")

    def test_u(self):
        wh = Warehouse()
        wh.load_warehouse("./testing/tabooCells/u.txt")
        expected_answer = "#######   #######\n#XXXXX#   #X    #\n#X    #   #     #\n#X    #   #     #\n#X    #   #     #\n#X    X# #X    X#\n #X    X#X    X# \n  #XXXXXXXXXXX#  \n   ###########   "
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_u passed! :)")
     
     #actual warehouse layout problem testing, 1 from each category of easy,medium,hard,impossible
    def test_easy(self):
        wh = Warehouse()
        wh.load_warehouse("./testing/tabooCells/warehouse_09.txt")
        expected_answer = "##### \n#  X##\n#X  X#\n##X  #\n ##X #\n  ## #\n   ###"
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_easyWarehouse passed! :)")
    
    def test_medium(self):
        wh = Warehouse()
        wh.load_warehouse("./testing/tabooCells/warehouse_147.txt")
        expected_answer = "       #####\n########XXX#\n#        # #\n#X ###X    #\n##   X#XXXX#\n #    X#####\n #X # X#    \n ## # X#    \n  #XXX##    \n  #####     "
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_mediumWarehouse passed! :)")
    
    def test_hard(self):
        wh = Warehouse()
        wh.load_warehouse("./testing/tabooCells/warehouse_111.txt")
        expected_answer = "######   \n#XXXX####\n#X      #\n#X      #\n######  #\n  #XX# X#\n  #X   ##\n  #X   X#\n  #X   X#\n  ##  #X#\n   #XXXX#\n   ######"
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_hardWarehouse passed! :)")

    
    def test_impossible(self):
        wh = Warehouse()
        wh.load_warehouse("./testing/tabooCells/warehouse_5n.txt")
        expected_answer = " #### #### \n##XX###XX##\n#X  #X#  X#\n#X       X#\n###     ###\n #XXXXXXX# \n###########"
        actual_answer = solver.taboo_cells(wh)
        self.assertEqual(expected_answer, actual_answer, 'Expected Answer is:\n{}\nhowever the actual answer is \n{}'.format(expected_answer, actual_answer))
        print("test_impossibleWarehouse passed! :)")

if __name__ == "__main__":
    unittest.main(exit=False)




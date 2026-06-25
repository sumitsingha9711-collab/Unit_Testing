import unittest
from employee import employee


class testemployee(unittest.TestCase):
    
    def setUp(self):
        self.emp_1 = employee("sumit", "singh", 60000)
        self.emp_2 = employee("sunny", "singh", 50000)   
        
    def tearDown(self):
        pass  

    def test_email(self):
        self.assertEqual(self.emp_1.email, "sumit.singh@email.com")
        self.assertEqual(self.emp_2.email, "sunny.singh@email.com")

        self.emp_1.first = "jhon"
        self.emp_2.first = "jane"

        self.assertEqual(self.emp_1.email, "jhon.singh@email.com")
        self.assertEqual(self.emp_2.email, "jane.singh@email.com")

    def test_fullname(self):
        self.assertEqual(self.emp_1.fullname, "sumit singh")
        self.assertEqual(self.emp_2.fullname, "sunny singh")

        self.emp_1.first = "jhon"
        self.emp_2.first = "jane"

        self.assertEqual(self.emp_1.fullname, "jhon singh")
        self.assertEqual(self.emp_2.fullname, "jane singh")
        
    def test_apply_raise(self):
        self.emp_1.apply_raise()
        self.emp_2.apply_raise()
        
        self.assertEqual(self.emp_1.pay, 63000)
        self.assertEqual(self.emp_2.pay, 52500)

if __name__ == '__main__':
    unittest.main()
import unittest

def suite():
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    from . import test_services, test_routes
    
    suite.addTests(loader.loadTestsFromModule(test_services))
    suite.addTests(loader.loadTestsFromModule(test_routes))
    
    return suite
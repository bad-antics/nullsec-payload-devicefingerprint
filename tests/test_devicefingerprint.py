import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from nullsec_payload_devicefingerprint.core import DeviceFingerprinter

class TestFP(unittest.TestCase):
    def test_vendor(self):
        f=DeviceFingerprinter()
        self.assertEqual(f.lookup_vendor("3C:22:FB:AA:BB:CC"),"Apple")
    def test_fingerprint(self):
        f=DeviceFingerprinter()
        r=f.fingerprint("3C:22:FB:AA:BB:CC",64)
        self.assertEqual(r["vendor"],"Apple")

if __name__=="__main__": unittest.main()

"""DeviceFingerprint Engine"""
import json,re,hashlib

class DeviceFingerprinter:
    OUI_DB={"00:50:56":"VMware","00:0C:29":"VMware","3C:22:FB":"Apple","DC:A6:32":"Raspberry Pi",
            "B8:27:EB":"Raspberry Pi","00:1A:A0":"Dell","8C:F5:A3":"Samsung","AC:37:43":"HTC"}
    
    def lookup_vendor(self,mac):
        oui=mac[:8].upper()
        return self.OUI_DB.get(oui,"Unknown")
    
    def fingerprint(self,mac,ttl=64,user_agent="",open_ports=None):
        vendor=self.lookup_vendor(mac)
        os_guess="Windows" if ttl>100 else "Linux/Mac" if ttl==64 else "Unknown"
        fp_hash=hashlib.md5(f"{mac}{ttl}{user_agent}".encode()).hexdigest()[:12]
        return {"mac":mac,"vendor":vendor,"os_guess":os_guess,"fingerprint":fp_hash,
                "ports":open_ports or [],"confidence":"HIGH" if user_agent else "MEDIUM"}

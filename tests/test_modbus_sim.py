import unittest
from host.modbus_sim import crc16, response

class ModbusTests(unittest.TestCase):
    def test_crc_reference_vector(self):
        self.assertEqual(crc16(bytes.fromhex("01 03 00 00 00 0a")), 0xcdc5)
    def test_read_two_registers(self):
        q=bytes.fromhex("01 03 00 00 00 02 c4 0b")
        self.assertEqual(response(q,(123,456)).hex(" "), "01 03 04 00 7b 01 c8 8a 2c")
    def test_bad_crc_rejected(self):
        with self.assertRaises(ValueError):
            response(bytes.fromhex("01 03 00 00 00 02 00 00"))

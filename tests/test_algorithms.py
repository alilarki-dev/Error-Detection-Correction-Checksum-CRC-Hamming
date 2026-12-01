import unittest
from checksum.checksum import add_words, checksum, validate_words, validate_received
from crc.crc import divide, encode, verify, validate_generator
from hamming.hamming import encode as hencode, decode, syndrome

class ChecksumTests(unittest.TestCase):
    def test_end_around_carry(self):
        self.assertEqual(add_words(['11111111','00000001']), '00000001')
        self.assertEqual(checksum(['11111111','00000001']), '11111110')
    def test_clean_and_error(self):
        words=['10101010','01010101']
        c=checksum(words)
        self.assertTrue(validate_received(words, words))
        changed=['10101011','01010101']
        self.assertFalse(validate_received(words, changed))
        self.assertFalse(validate_received(words, ['10101010','01010100']))
    def test_leading_zero_and_invalid(self):
        self.assertEqual(checksum(['00000001','00000001']), '11111101')
        for bad in [[], ['10','1'], ['102'], ['0001','000']]:
            with self.assertRaises(ValueError): validate_words(bad)
        with self.assertRaises(ValueError): validate_received(['0001'], ['0001','0000'])

class CRCTests(unittest.TestCase):
    def test_textbook(self):
        self.assertEqual(divide('11010110110000','10011'), '1110')
        self.assertEqual(encode('1101011011','10011'), '11010110111110')
        self.assertEqual(verify('11010110111110','10011'), '0000')
    def test_mutations(self):
        code=encode('1101011011','10011')
        self.assertEqual(verify(code,'10011'), '0000')
        for i in [0, 5, len(code)-1]:
            x=list(code); x[i]='1' if x[i]=='0' else '0'
            self.assertNotEqual(verify(''.join(x),'10011'), '0000')
    def test_invalid_generator(self):
        for g in ['', '1', '0101', '1010', '10x1']:
            with self.assertRaises(ValueError): validate_generator(g)

class HammingTests(unittest.TestCase):
    def test_expected(self): self.assertEqual(hencode('1011'), '0110011')
    def test_correct_every_bit(self):
        code=hencode('1011')
        for i in range(len(code)):
            x=list(code); x[i]='1' if x[i]=='0' else '0'
            syn, corrected, data=decode(''.join(x))
            self.assertEqual(syn, i+1); self.assertEqual(corrected, code); self.assertEqual(data, '1011')
    def test_invalid(self):
        for bad in ['', '102', 'abc']:
            with self.assertRaises(ValueError): hencode(bad)
            with self.assertRaises(ValueError): decode(bad)

if __name__ == '__main__': unittest.main()

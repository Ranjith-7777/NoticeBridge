import unittest
from noticebridge import translate_notice, sections
class Tests(unittest.TestCase):
    def test_sections(self):
        self.assertEqual(sections("one\n\ntwo"), ["one","two"])
    def test_flag_missing_link(self):
        result=translate_notice("Read https://example.org", "ta-IN","test",lambda *args:"வாசிக்கவும்")
        self.assertEqual(result[0]["missing_links"],["https://example.org"])
    def test_long_input(self):
        with self.assertRaises(ValueError): sections("x"*901)
if __name__ == "__main__": unittest.main()

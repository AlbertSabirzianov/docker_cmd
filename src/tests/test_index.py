import unittest

from app.utils.index import ObjIndex


class ObjIndexTests(unittest.TestCase):
    def test_new_index_starts_at_zero(self):
        self.assertEqual(ObjIndex().value, 0)

    def test_clear_resets_selection_and_can_be_repeated(self):
        index = ObjIndex()
        index.value = 7
        index.clear()
        self.assertEqual(index.value, 0)
        index.clear()
        self.assertEqual(index.value, 0)

    def test_clearing_one_selection_preserves_the_other(self):
        images = ObjIndex()
        tags = ObjIndex()
        images.value = 3
        tags.value = 5
        tags.clear()
        self.assertEqual(images.value, 3)
        self.assertEqual(tags.value, 0)


if __name__ == "__main__":
    unittest.main()

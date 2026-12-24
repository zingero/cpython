# Decrement test.

import unittest


class DecrementTest(unittest.TestCase):
    def testBasic(self):
        x = 3
        x--
        self.assertEqual(x, 2)
        x--
        self.assertEqual(x, 1)
        x --
        self.assertEqual(x, 0)

    def test_in_loop(self):
        original_x = x = 2
        decrementation_number = 10
        START_FROM_INDEX_ONE = 1
        for i in range(START_FROM_INDEX_ONE, decrementation_number + START_FROM_INDEX_ONE):
            x--
            self.assertEqual(x, original_x - i)

    def test_backward_compatibility_for_minusminus_token(self):
        self.assertEqual(1--1, 2)
        self.assertEqual(1-- 1, 2)
        x = 2
        self.assertEqual(x--1, 3)
        self.assertEqual(x-- 1, 3)
        self.assertEqual(x--x, 4)
        self.assertEqual(--x, 2)

    def test_trailing_whitespace_and_end_of_input(self):
        import codeop
        for source in ('x--', 'x-- ', 'x--\t ', 'x-- \n'):
            with self.subTest(source=source):
                namespace = {'x': 2}
                exec(compile(source, '<test>', 'exec'), namespace)
                self.assertEqual(namespace['x'], 1)
                self.assertIsNotNone(codeop.compile_command(source))


if __name__ == '__main__':
    unittest.main()

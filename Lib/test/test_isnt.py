# isnt test.

import ast
import unittest


class IsntTest(unittest.TestCase):
    def testEquals(self):
        x = 2
        y = 2
        self.assertFalse(x isnt y)

    def testDiffers(self):
        x = 2
        y = 3
        self.assertTrue(x isnt y)

    def test_ast_roundtrip(self):
        source = "a isnt b"
        tree = ast.parse(source, mode="eval")
        self.assertIsInstance(tree.body.ops[0], ast.Isnt)
        self.assertEqual(ast.unparse(tree), source)
        self.assertTrue(eval(compile(tree, "<test>", "eval"),
                             {"a": object(), "b": object()}))
        value = object()
        self.assertFalse(eval(compile(tree, "<test>", "eval"),
                              {"a": value, "b": value}))
        self.assertIsInstance(ast.parse("a is not b", mode="eval").body.ops[0],
                              ast.IsNot)


if __name__ == '__main__':
    unittest.main()

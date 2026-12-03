"""End-to-end tests of the command line tool."""
import os
import tempfile
import unittest

from confgen.cli import EXIT_ERROR, EXIT_OK, main


class CliTests(unittest.TestCase):
    """Run main() on temporary files."""

    def setUp(self):
        """Create a temporary directory."""
        self.tmp = tempfile.TemporaryDirectory()
        self.src = os.path.join(self.tmp.name, "in.conf")
        self.dst = os.path.join(self.tmp.name, "out.yaml")

    def tearDown(self):
        """Remove the temporary directory."""
        self.tmp.cleanup()

    def write_input(self, text):
        """Write the input file."""
        with open(self.src, "w", encoding="utf-8") as handle:
            handle.write(text)

    def read_output(self):
        """Read the output file."""
        with open(self.dst, encoding="utf-8") as handle:
            return handle.read()

    def test_success(self):
        """Valid input produces YAML."""
        self.write_input("a := 1;\nb := << 1, 2 >>;\n")
        code = main(["-i", self.src, "-o", self.dst])
        self.assertEqual(code, EXIT_OK)
        self.assertEqual(self.read_output(), "a: 1\nb:\n- 1\n- 2\n")

    def test_syntax_error(self):
        """Invalid input gives an error code."""
        self.write_input("a := ;")
        code = main(["-i", self.src, "-o", self.dst])
        self.assertEqual(code, EXIT_ERROR)

    def test_missing_input_file(self):
        """Missing input file gives an error code."""
        code = main(["-i", self.src, "-o", self.dst])
        self.assertEqual(code, EXIT_ERROR)

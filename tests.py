# tests.py

import unittest
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.write_file import write_file
from functions.run_python import run_python_file


# class TestFileInfo(unittest.TestCase):
# def test_current_directory(self):
#     print("result for current directory: ")
#     ret = get_files_info("calculator", ".")
#     print(ret)
#     # self.assertEqual(ret, " - main.py: file_size=576 bytes, is_dir=False\n - tests.py: file_size=1343 bytes, is_dir=False\n - pkg: file_size=92 bytes, is_dir=True")
#
# def test_pkg_directory(self):
#     print("Result for 'pkg' directory:")
#     ret = get_files_info("calculator", "pkg")
#     print(ret)
#     # self.assertEqual(ret, " - calculator.py: file_size=1739 bytes, is_dir=False\nrender.py: file_size=768 bytes, is_dir=False\n")
#
# def test_absolute_bin(self):
#     print("Result for '/bin' directory:")
#     ret = get_files_info("calculator", "/bin")
#     print(ret)
#     # self.assertEqual(ret, "Error: Cannot list \"/bin\" as it is outside the permitted working directory")
#
# def test_parent_directory(self):
#     print("Result for '../' directory")
#     ret = get_files_info("calculator", "../")
#     print(ret)
#     # self.assertEqual(ret, "Error: Cannot list \"../\" as it is outside the permitted working directory")

# class TestFileContent(unittest.TestCase):
#     def test_truncate(self):
#         print(get_file_content("calculator", "lorem.txt"))
#     def test_main(self):
#         print(get_file_content("calculator", "main.py"))
#     def test_calculator(self):
#         print(get_file_content("calculator", "pkg/calculator.py"))
#     def test_cat(self):
#         print(get_file_content("calculator", "/bin/cat"))
#     def test_not_exist(self):
#         print(get_file_content("calculator", "pkg/does_not_exist.py"))

# class TestWriteFile(unittest.TestCase):
#     def test_write1(self):
#         print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
#     def test_write2(self):
#         print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
#     def test_write3(self):
#         print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))


class TestExecuteCode(unittest.TestCase):
    def test1(self):
        print(run_python_file("calculator", "main.py"))

    def test2(self):
        print(run_python_file("calculator", "main.py", ["3 + 5"]))

    def test3(self):
        print(run_python_file("calculator", "tests.py"))

    def test4(self):
        print(run_python_file("calculator", "../main.py"))

    def test5(self):
        print(run_python_file("calculator", "nonexistent.py"))


if __name__ == "__main__":
    unittest.main()

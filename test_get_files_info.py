from functions.get_files_info import get_files_info

expected_cases = [
    ("calculator", "."),
    ("calculator", "pkg"),
    ("calculator", "/bin"), 
    ("calculator", "../")
]

def test(dir, sub):
    sub_name = ""
    if sub == ".":
        sub_name = "current"
    else:
        sub_name = f"'{sub}'"
    print(f"Result for {sub_name} directory:")
    result = get_files_info(dir, sub)
    print(result)

def main():
    for case in expected_cases:
        test(*case)

main()
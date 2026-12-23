import sys
import json
import importlib.util
import os

def load_module(path):
    module_name = os.path.splitext(os.path.basename(path))[0]
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def run_tests(module_path, tests_path):
    module = load_module(module_path)
    with open(tests_path, "r", encoding="utf-8") as f:
        tests = json.load(f)

    print("=" * 50)
    print(f"Имя модуля: {os.path.basename(module_path)}")
    print("=" * 50)
    print("Задание:")
    for t in tests:
        if "task" in t:
            print(f"- {t['task']}")
    print("\nРезультаты тестов:")

    passed = 0
    failed = 0

    for t in tests:
        func_name = t["function"]
        params = t.get("params", [])
        expected = t["expected"]
        test_name = t.get("name", func_name)

        try:
            func = getattr(module, func_name)
            actual = func(*params)
            if actual == expected:
                print(f"[{test_name}] Успех")
                passed += 1
            else:
                print(f"[{test_name}] Ошибка: Несоответствие ответов (ожидалось {expected}, получено {actual})")
                failed += 1
        except Exception as e:
            print(f"[{test_name}] Ошибка: {e}")
            failed += 1

    print("-" * 50)
    print(f"Итого: успешно {passed}, ошибок {failed}")

if __name__ == "__main__":
    module_path = sys.argv[1] if len(sys.argv) > 1 else "module.py"
    tests_path = sys.argv[2] if len(sys.argv) > 2 else "tests.json"
    run_tests(module_path, tests_path)
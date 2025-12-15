"""
Final Verification Script
Runs all tests and confirms application is ready
"""
import subprocess
import sys

def run_test(name, command):
    """Run a test command and return success status"""
    print(f"\n{'='*60}")
    print(f"Testing: {name}")
    print('='*60)
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=10)
        print(result.stdout)
        if result.returncode == 0:
            print(f"[OK] {name} passed!")
            return True
        else:
            print(f"[ERROR] {name} failed!")
            print(result.stderr)
            return False
    except subprocess.TimeoutExpired:
        print(f"[TIMEOUT] {name} took too long")
        return False
    except Exception as e:
        print(f"[ERROR] {name} error: {e}")
        return False

def main():
    print("\n" + "="*60)
    print("GYM MANAGEMENT SYSTEM - FINAL VERIFICATION")
    print("="*60)
    
    tests = [
        ("Database Schema", "python check_schema.py"),
        ("Database Queries", "python test_database.py"),
    ]
    
    results = []
    for name, command in tests:
        results.append(run_test(name, command))
    
    print("\n" + "="*60)
    print("VERIFICATION SUMMARY")
    print("="*60)
    
    for i, (name, _) in enumerate(tests):
        status = "[PASS]" if results[i] else "[FAIL]"
        print(f"{status} {name}")
    
    all_passed = all(results)
    
    print("\n" + "="*60)
    if all_passed:
        print("[SUCCESS] ALL TESTS PASSED - APPLICATION IS READY!")
        print("="*60)
        print("\nTo run the application:")
        print("  python main.py")
        print("\nLogin credentials:")
        print("  Username: admin")
        print("  Password: password")
    else:
        print("[FAILED] SOME TESTS FAILED - PLEASE REVIEW ERRORS")
    print("="*60)
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())

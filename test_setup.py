# Test script to verify database and application setup
import sqlite3
import os

def test_database():
    """Test if the database is properly initialized"""
    db_path = 'script_runner.db'
    
    if not os.path.exists(db_path):
        print("❌ Database file not found")
        return False
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Test tables exist
        tables = ['users', 'scripts', 'execution_nodes', 'execution_history']
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        existing_tables = [row[0] for row in cursor.fetchall()]
        
        for table in tables:
            if table in existing_tables:
                print(f"✅ Table '{table}' exists")
            else:
                print(f"❌ Table '{table}' missing")
                return False
        
        # Test admin user exists
        cursor.execute("SELECT username, role FROM users WHERE role='admin'")
        admin_user = cursor.fetchone()
        
        if admin_user:
            print(f"✅ Admin user '{admin_user[0]}' exists")
        else:
            print("❌ Admin user not found")
            return False
        
        # Test default execution node exists
        cursor.execute("SELECT name, node_type FROM execution_nodes")
        nodes = cursor.fetchall()
        
        if nodes:
            print(f"✅ Execution nodes configured: {len(nodes)}")
            for node in nodes:
                print(f"   - {node[0]} ({node[1]})")
        else:
            print("❌ No execution nodes found")
            return False
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Database error: {e}")
        return False

def test_application_files():
    """Test if all required application files exist"""
    required_files = [
        'app.py',
        'requirements.txt',
        'templates/base.html',
        'templates/login.html',
        'templates/dashboard.html',
        'templates/scripts.html',
        'templates/add_script.html',
        'templates/edit_script.html',
        'templates/nodes.html',
        'templates/add_node.html',
        'templates/execute_script.html',
        'templates/history.html',
        'templates/execution_details.html'
    ]
    
    all_exist = True
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path}")
            all_exist = False
    
    return all_exist

def main():
    print("SCRIPT RUNNER APPLICATION TEST")
    print("=" * 50)
    
    print("\nTesting application files...")
    print("-" * 30)
    files_ok = test_application_files()
    
    print("\nTesting database...")
    print("-" * 30)
    db_ok = test_database()
    
    print("\nTest Summary:")
    print("-" * 30)
    if files_ok and db_ok:
        print("✅ All tests passed! Application is ready to use.")
        print("\nTo start the application:")
        print("1. Run: python app.py")
        print("2. Open browser to: http://localhost:5000")
        print("3. Login with: admin / admin123")
    else:
        print("❌ Some tests failed. Please check the errors above.")

if __name__ == "__main__":
    main()

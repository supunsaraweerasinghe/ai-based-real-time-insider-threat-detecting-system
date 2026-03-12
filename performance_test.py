# performance_test.py
import time
import pandas as pd
from detector import scan_email, scan_file, scan_logon

def test_performance():
    """Test system performance and speed"""
    print("\n⏱️  PERFORMANCE TEST\n")
    
    test_files = {
        'email': 'logs/email.csv',
        'file': 'logs/file.csv',
        'logon': 'logs/logon.csv'
    }
    
    for log_type, file_path in test_files.items():
        start_time = time.time()
        
        if log_type == 'email':
            results = scan_email(file_path)
        elif log_type == 'file':
            results = scan_file(file_path)
        else:
            results = scan_logon(file_path)
        
        end_time = time.time()
        duration = end_time - start_time
        
        num_records = len(pd.read_csv(file_path))
        records_per_sec = num_records / duration if duration > 0 else 0
        
        print(f"📊 {log_type.upper()} Scan:")
        print(f"   Records: {num_records}")
        print(f"   Time: {duration:.3f}s")
        print(f"   Speed: {records_per_sec:.1f} records/sec")
        print(f"   Alerts: {len(results)}\n")

if __name__ == "__main__":
    test_performance()
import os
import sys

# Ensure root directory is in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database.db import init_db, query_db
from database.seed import seed_data
from services.ai_service import ai_engine
from services.report_service import ReportService

def test_system():
    print("=" * 60)
    print("RUNNING SYSTEM INTEGRITY VERIFICATION...")
    print("=" * 60)
    
    # 1. Database Check
    try:
        from database.db import DATABASE_PATH
        # Remove database if exists to reset auto-increment primary keys
        if os.path.exists(DATABASE_PATH):
            try:
                os.remove(DATABASE_PATH)
            except Exception:
                pass
                
        # Re-bootstrap db structure
        init_db()
        seed_data()
        
        users_count = query_db("SELECT COUNT(*) as count FROM users", one=True)['count']
        students_count = query_db("SELECT COUNT(*) as count FROM students", one=True)['count']
        faculty_count = query_db("SELECT COUNT(*) as count FROM faculty", one=True)['count']
        marks_count = query_db("SELECT COUNT(*) as count FROM marks", one=True)['count']
        attendance_count = query_db("SELECT COUNT(*) as count FROM attendance", one=True)['count']
        
        print(f"[DB SUCCESS] Connected to SQLite database.")
        print(f"   - Users: {users_count}")
        print(f"   - Students: {students_count}")
        print(f"   - Faculty: {faculty_count}")
        print(f"   - Marks Entries: {marks_count}")
        print(f"   - Attendance Records: {attendance_count}")
        
    except Exception as e:
        print(f"[DB FAILED] Database verification failed: {e}")
        import traceback
        traceback.print_exc()
        return False

    # 2. AI Model Verification
    try:
        # Student 1: Harshitha (Excellent)
        alice_profile = ai_engine.get_student_prediction_profile(1)
        print(f"[AI SUCCESS] Model successfully predicted Madivada Hanu Harshitha standing:")
        print(f"   - Attendance: {alice_profile['attendance_rate']}%")
        print(f"   - Assignment Avg: {alice_profile['assignment_average']}%")
        print(f"   - Predicted Score: {alice_profile['predicted_score']}%")
        print(f"   - Is At Risk: {alice_profile['is_at_risk']}")
        
        # Student 2: Likitha (Poor)
        bob_profile = ai_engine.get_student_prediction_profile(2)
        print(f"[AI SUCCESS] Model successfully predicted Onteru Naga Likitha standing:")
        print(f"   - Attendance: {bob_profile['attendance_rate']}%")
        print(f"   - Assignment Avg: {bob_profile['assignment_average']}%")
        print(f"   - Predicted Score: {bob_profile['predicted_score']}%")
        print(f"   - Is At Risk: {bob_profile['is_at_risk']}")
        
        if not bob_profile['is_at_risk'] or alice_profile['is_at_risk']:
            print("[AI FAILED] AI Risk calculation rules did not evaluate correctly.")
            return False
            
    except Exception as e:
        print(f"[AI FAILED] ML prediction engine failed: {e}")
        import traceback
        traceback.print_exc()
        return False

    # 3. Report Compilation Check
    try:
        export_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', 'exports')
        os.makedirs(export_dir, exist_ok=True)
        
        pdf_path = os.path.join(export_dir, 'verify_report_card.pdf')
        excel_path = os.path.join(export_dir, 'verify_report_sheet.xlsx')
        
        ReportService.generate_pdf_report_card(1, pdf_path)
        ReportService.generate_excel_academic_summary(1, excel_path)
        
        if os.path.exists(pdf_path) and os.path.exists(excel_path):
            print(f"[REPORT SUCCESS] Successfully generated export files:")
            print(f"   - PDF: {pdf_path} ({os.path.getsize(pdf_path)} bytes)")
            print(f"   - Excel: {excel_path} ({os.path.getsize(excel_path)} bytes)")
            # Clean up test files
            os.remove(pdf_path)
            os.remove(excel_path)
        else:
            print("[REPORT FAILED] Report files were not found on disk after generation.")
            return False
            
    except Exception as e:
        print(f"[REPORT FAILED] Report compiler crashed: {e}")
        import traceback
        traceback.print_exc()
        return False
        
    print("=" * 60)
    print("SYSTEM HEALTHY - ALL VERIFICATIONS COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    return True

if __name__ == "__main__":
    success = test_system()
    sys.exit(0 if success else 1)

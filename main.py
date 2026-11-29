from config import LAB_CONFIG
from modules.validation import load_json, log_activity, ensure_dirs
from modules.scheduler import run_scheduler_menu
from modules.memory_manager import run_memory_menu
from modules.banker import run_banker_menu
from modules.disk_scheduler import run_disk_menu
from modules.analytics import run_analytics

def main():
    ensure_dirs(); workloads=load_json('data/workloads.json', [])
    while True:
        print('\n=== LabSync 2.0 | OS Resource Allocation Simulator ===')
        print('1 CPU Scheduling  2 Memory  3 Banker/Deadlock  4 Disk Scheduling')
        print('5 Analytics/Charts  6 Lab Overview  7 Bash System Info  8 Exit')
        choice=input('Choose: ').strip()
        try:
            if choice=='1': run_scheduler_menu(workloads)
            elif choice=='2': run_memory_menu(workloads)
            elif choice=='3': run_banker_menu()
            elif choice=='4': run_disk_menu(workloads)
            elif choice=='5': run_analytics(workloads)
            elif choice=='6': print('Computers:',LAB_CONFIG['computers'],'| RAM:',LAB_CONFIG['ram_gb_per_computer'],'GB each | CPU cores:',LAB_CONFIG['cpu_cores_per_computer'],'| Printers:',LAB_CONFIG['printers'],'| Storage:',LAB_CONFIG['storage_gb_per_computer'],'GB')
            elif choice=='7':
                from core.system_info import display_system_info
                display_system_info()
            elif choice=='8': log_activity('Application exited'); print('Goodbye!'); break
            else: print('Select a valid menu option.')
        except Exception as e: print('Handled error:',e); log_activity(f'Error: {e}')
if __name__=='__main__': main()

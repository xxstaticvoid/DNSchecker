###================
# AUTHOR = Joseph Ebersole
# DATE = 12-AUG-2025
# DESC = Consistently check for DNS on site to be updated
###=====================

import subprocess
import time


def main():
    print('STARTING...')
    count = 0

    FREQUENCY_IN_SECONDS = 30
    SERVER = 'https://www.lazytradingapp.site'

    while True:
        try:
            result = subprocess.run(['nslookup', SERVER], check=True, text=True, capture_output=True)
            result_formated = result.stdout.strip().split()
            address = result_formated[-1]
        except Exception as e:
            print('Error')
            print(f'Exiting after {count} attempts for {e} ')
            return
        count += 1
        print(f"Attempt: {count}: ")
        print(f"{SERVER} -> {address}")
        time.sleep(FREQUENCY_IN_SECONDS)
if __name__ == '__main__':
    main()

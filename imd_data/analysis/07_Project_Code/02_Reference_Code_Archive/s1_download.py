# S1: download IMD 0.25-degree daily rainfall, one year at a time, with retries
import imdlib as imd, time, os
RAW = '../data/raw'                      # imdlib creates RAW/rain/<year>.grd
os.makedirs(RAW, exist_ok=True)
for year in range(1901, 2025):
    if os.path.exists(f'{RAW}/rain/{year}.grd'):
        continue                         # already downloaded: skip
    for attempt in range(8):
        try:
            imd.get_data('rain', year, year, fn_format='yearwise', file_dir=RAW)
            break
        except Exception as err:         # the IMD server sometimes resets connections
            print('retry', year, attempt, err)
            time.sleep(30 * (attempt + 1))
    time.sleep(5)                        # be polite to the server
print('finished')

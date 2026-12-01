# کارگاه کدگذاری خطا | Error Coding Workshop

این مخزن سه پروژه مستقل و قابل اجرا با Python استاندارد دارد. کدها با حروف ASCII نوشته شده‌اند و توضیحات فارسی هستند.

This repository contains three independent, runnable projects implemented with standard Python. Source code uses ASCII characters, with Persian documentation.

## Zenodo DOIها | Zenodo DOIs

[![Checksum project DOI](https://zenodo.org/badge/DOI/10.5281%2Fzenodo.24718968.svg)](https://doi.org/10.5281/zenodo.24718968)
[![CRC project DOI](https://zenodo.org/badge/DOI/10.5281%2Fzenodo.24719541.svg)](https://doi.org/10.5281/zenodo.24719541)
[![Hamming project DOI](https://zenodo.org/badge/DOI/10.5281%2Fzenodo.24719808.svg)](https://doi.org/10.5281/zenodo.24719808)

- **Checksum:** [https://doi.org/10.5281/zenodo.24718968](https://doi.org/10.5281/zenodo.24718968)
- **CRC:** [https://doi.org/10.5281/zenodo.24719541](https://doi.org/10.5281/zenodo.24719541)
- **Hamming:** [https://doi.org/10.5281/zenodo.24719808](https://doi.org/10.5281/zenodo.24719808)

## نیازمندی | Requirements

Python 3.8 یا جدیدتر؛ هیچ کتابخانه خارجی لازم نیست.

Python 3.8 or newer. No external libraries are required.

## اجرا | Usage

از ریشه مخزن اجرا کنید:

Run the following commands from the repository root:

```bash
python checksum/checksum.py 11111111 00000001
python checksum/checksum.py 11111111 00000001 --received 11111110 00000001
python crc/crc.py 1101011011 10011
python crc/crc.py 1101011011 10011 --received 11010110111111
python hamming/hamming.py 1011
python hamming/hamming.py 1011 --flip 4
```

## روش‌ها و محدودیت‌ها | Methods and limitations

- **Checksum:** واژه‌های دودویی هم‌عرض با جمع متمم یک، انتقال دورانی carry و سپس مکمل‌گیری. گیرنده checksum فرستنده را با واژه‌های دریافتی جمع می‌کند؛ مجموع همه یک‌ها معتبر است. این روش همه خطاها را آشکار نمی‌کند.
- **CRC:** تقسیم طولانی چندجمله‌ای با XOR و ارسال کلمه سیستماتیک. مولد باید دودویی، حداقل دو بیت، و با ۱ شروع و تمام شود. باقی‌مانده صفر اعتبار را نشان می‌دهد.
- **Hamming:** parity زوج، شماره‌گذاری موقعیت‌ها از چپ به راست با شروع از ۱ و parity در توان‌های ۲. syndrome یک خطای تک‌بیتی را اصلاح می‌کند. Hamming ساده خطاهای دو بیتی را به‌طور قابل اتکا تشخیص نمی‌دهد.

- **Checksum:** Equal-width binary words are processed with one’s-complement addition, end-around carry, and complementation. The receiver adds the sender checksum to the received words; an all-ones sum is valid. This method does not detect every possible error.
- **CRC:** Polynomial long division with XOR and systematic transmission. The generator must be binary, contain at least two bits, and start and end with `1`. A zero remainder indicates validity.
- **Hamming:** Even parity is used, positions are numbered from left to right starting at 1, and parity positions are powers of 2. The syndrome corrects a single-bit error. Basic Hamming coding does not reliably detect two-bit errors.

ورودی نامعتبر با پیام دوستانه argparse رد می‌شود و برای ورودی عادی traceback نمایش داده نمی‌شود. هر اسکریپت تابع‌های قابل import دارد.

Invalid input is rejected with a friendly `argparse` message, and normal input does not produce a traceback. Each script exposes importable functions.

## آزمون و بازتولید | Testing and reproduction

```bash
python -m unittest discover -s tests -v
```

نمونه خروجی واقعی در `outputs/sample-runs.txt` است.

A real sample run is available in `outputs/sample-runs.txt`.

## ساختار | Structure

- `checksum/`: `checksum.py` و README پروژه | `checksum.py` and project README
- `crc/`: `crc.py` و README پروژه | `crc.py` and project README
- `hamming/`: `hamming.py` و README پروژه | `hamming.py` and project README
- `tests/`: آزمون‌های unittest | unittest tests
- `outputs/`: اجرای نمونه | sample runs

## انتشار در Zenodo | Publishing to Zenodo

برای هر پروژه، فایل ZIP مربوط به همان پروژه را جداگانه در Zenodo بارگذاری کنید:

Upload each project ZIP separately to Zenodo:

- `checksum-project.zip` → DOI: [10.5281/zenodo.24718968](https://doi.org/10.5281/zenodo.24718968)
- `crc-project.zip` → DOI: [10.5281/zenodo.24719541](https://doi.org/10.5281/zenodo.24719541)
- `hamming-project.zip` → DOI: [10.5281/zenodo.24719808](https://doi.org/10.5281/zenodo.24719808)

در metadata هر رکورد، URL مخزن GitHub را به‌عنوان منبع یا پیوند وارد کنید. سه release از یک مخزن، snapshotهای جدا از همان مخزن هستند و هر snapshot کل مخزن را شامل می‌شود؛ برای ایجاد سه DOI مستقل، هر پروژه باید به‌صورت ZIP جداگانه منتشر شود.

For each record, add the GitHub repository URL as the source or related link in the Zenodo metadata. Three releases from one repository are separate snapshots of the same repository, and each snapshot contains the whole repository; publish each project as a separate ZIP to keep the three projects associated with independent DOIs.

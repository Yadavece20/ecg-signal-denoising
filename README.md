# ECG Signal Denoising and Heart-Rate Estimation in Python

A biomedical signal processing project that takes a real human ECG recording, removes noise with a digital filter, detects every heartbeat automatically, and calculates the heart rate — verified against expert annotations.

**Author:** Santosh Yadav — B.Tech ECE, 2nd Year, UCET, Vinoba Bhave University, Hazaribag

## Results (verified)

| Measure | Result |
|---|---|
| Record tested | MIT-BIH Record 100, first 60 seconds (360 Hz) |
| Filter | Butterworth band-pass, 5–15 Hz (order 4, zero-phase `filtfilt`) |
| R-peak detector | `scipy.signal.find_peaks` (distance=200, prominence=0.3) |
| Annotated beats | 75 |
| Beats matched | **74 / 75 (98.7%)** |
| Mean RR interval | 0.812 s |
| Heart rate | **73.9 bpm** (normal resting range) |

![ECG Result](ecg_result.png)

## How it works
1. **Load** — `wfdb` downloads MIT-BIH Record 100 and its expert annotations from PhysioNet
2. **Filter** — Butterworth band-pass 5–15 Hz removes baseline wander (<5 Hz) and muscle/mains noise (>15 Hz), keeping the QRS complex
3. **Detect** — `find_peaks` finds the R-peak of each heartbeat
4. **Measure** — Heart rate = 60 / mean RR interval
5. **Check** — Each detected peak is compared with the expert annotations (tolerance 75 samples)
6. **Plot** — Raw signal, filtered signal and detected R-peaks saved to `ecg_result.png`

## Run it yourself
```bash
pip install -r requirements.txt
python ecg_denoise.py
```
Expected output: `Heart Rate: 73.9 bpm`, `Matched beats: 74 / 75 (98.7%)`

## Tools & cost
Python 3, wfdb, numpy, scipy, matplotlib — all free and open-source. Dataset: MIT-BIH Arrhythmia Database, PhysioNet. **Total project cost: Rs 0.**

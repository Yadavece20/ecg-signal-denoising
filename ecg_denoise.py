import wfdb
import numpy as np
from scipy.signal import butter, filtfilt, find_peaks
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# 1. Load Record 100 - first 60 seconds at 360 Hz
record = wfdb.rdrecord('100', pn_dir='mitdb', sampto=360*60)
signal = record.p_signal[:, 0]
ann = wfdb.rdann('100', 'atr', pn_dir='mitdb', sampto=360*60)

# 2. Butterworth band-pass filter, 5-15 Hz
b, a = butter(4, [5, 15], btype='band', fs=360)
filtered = filtfilt(b, a, signal)

# 3. Detect R-peaks
peaks, _ = find_peaks(filtered, distance=200, prominence=0.3)

# 4. Measure heart rate
rr = np.diff(peaks) / 360  # RR intervals in seconds
heart_rate = 60 / rr.mean()
print(f"Heart Rate: {heart_rate:.1f} bpm")
print(f"Total R-peaks found: {len(peaks)}")
print(f"Mean RR interval: {rr.mean():.3f} s")

# 5. Check against expert annotations (tolerance: 75 samples = ~0.21s)
annotated = ann.sample
matched = sum(1 for p in peaks if np.min(np.abs(annotated - p)) <= 75)
print(f"Annotated beats: {len(annotated)}")
print(f"Matched beats: {matched} / {len(annotated)} ({matched/len(annotated)*100:.1f}%)")

# 6. Plot raw, filtered + peaks, save
fig, axes = plt.subplots(2, 1, figsize=(12, 6), sharex=True)
axes[0].plot(signal[:3600]); axes[0].set_title("Raw ECG - Record 100 (first 10s)"); axes[0].set_ylabel("mV")
axes[1].plot(filtered[:3600]); axes[1].set_title("Filtered ECG (5-15 Hz) with R-peaks")
p10 = peaks[peaks < 3600]
axes[1].plot(p10, filtered[p10], 'ro', markersize=4)
axes[1].set_ylabel("mV"); axes[1].set_xlabel("Samples (360 Hz)")
plt.tight_layout(); plt.savefig("ecg_result.png", dpi=150)
print("Saved: ecg_result.png")

import numpy as np
import matplotlib.pyplot as plt
import scipy.io.wavfile as wav
import scipy.signal as signal


def detect_note(data, sample_rate):
    #y(t)=sin(2*pi*f*t + phi) i guess don't rlly need to worry about the phase for now 
    #also don't need amplitude for now bc we're only trying to find out the frequency of the note not how loud the note is

    # Ensure the audio data is single-channel (mono)
    if(data.ndim == 2):
        data = np.mean(data, axis=1)
    if np.max(np.abs(data)) == 0:
        return None, None
    
    # Convert the audio signal into its frequency spectrum.
    window = np.hanning(len(data))
    windowed_data = data * window
    fft_values = np.fft.rfft(windowed_data)
    frequencies = np.fft.rfftfreq(len(data), 1/sample_rate)
    spectrum = np.abs(fft_values)

    # Identify significant frequencies and filter out unwanted noise.
    peaks = signal.find_peaks(spectrum, prominence=np.max(spectrum) * 0.01, distance=5)[0]
    peak_frequencies = frequencies[peaks]
    peak_magnitudes = spectrum[peaks]
    valid = (peak_frequencies >= 15) & (peak_frequencies <= 5000)
    peak_frequencies = peak_frequencies[valid]
    peak_magnitudes = peak_magnitudes[valid]
    if(len(peak_frequencies) == 0):
        return None, None
    print("Number of peaks:", len(peak_frequencies))
    print("Highest detected peak:", np.max(peak_frequencies))
    print("Lowest detected peak:", np.min(peak_frequencies))

    # Analyze the detected frequencies to determine the fundamental frequency.
    best_frequency = None
    best_score = 0
    candidate = None
    for i in range(len(peak_frequencies)):
        candidate = peak_frequencies[i]
        score = 0
        half_frequency = candidate / 2
        differences = np.abs(peak_frequencies - half_frequency)
        closest_peak = np.argmin(differences)
        if differences[closest_peak] / half_frequency < 0.03:
            score -= 1
        for harmonic in range(1, 9):
            expected_frequency = candidate * harmonic
            differences = np.abs(peak_frequencies - expected_frequency)
            closest_peak = np.argmin(differences)
            if differences[closest_peak] / expected_frequency < 0.015:
                strength = peak_magnitudes[closest_peak] / np.max(peak_magnitudes)
                score += strength / harmonic
        if candidate < 350:
            print(f"{candidate:.2f} Hz: {score}")
        if score > best_score:
            best_score = score
            best_frequency = candidate
    if best_frequency is None:
        return None, None

    # Convert the fundamental frequency into a musical note and octave.
    # A440 as the midpoint where you linearlize the frequency you get to determine the note
    note_number = 69 + 12 * np.log2(best_frequency / 440)
    note_octave = int(note_number // 12)-1
    note_name = ["C", "C#", "D", "D#", "E", "F",
                 "F#", "G", "G#", "A", "A#", "B"][int(round(note_number)) % 12]
    return note_name, note_octave


def load_wav(file_path):
    sample_rate, data = wav.read(file_path)
    return data, sample_rate

def main():
    file_path = ".wav" #Put your wav file here
    data, sample_rate = load_wav(file_path)
    note_name, note_octave = detect_note(data, sample_rate)

    if note_name == None:
        print("No note detected.")
    else:
        print(f"Detected note: {note_name} {note_octave}")


if __name__ == "__main__":
    main()